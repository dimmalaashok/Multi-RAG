import time
import uuid
import streamlit as st
from graph.turn_input import build_turn_input

# ----------------------------------------------------------------------
# 1. Page setup
# ----------------------------------------------------------------------
st.set_page_config(
    page_title="Enterprise Policy Assistant",
    page_icon="📄",
    layout="centered",
)


# ----------------------------------------------------------------------
# 2. Load the graph once
# ----------------------------------------------------------------------
@st.cache_resource
def load_graph():
    from graph.main_graph import app
    return app


try:
    graph = load_graph()
except Exception as e:
    st.error(
        "The assistant could not start. Check your .env keys, the PDF files "
        "in docs/ and the package imports."
    )
    st.exception(e)
    st.stop()


# ----------------------------------------------------------------------
# 3. Helpers (ported from POC 1)
# ----------------------------------------------------------------------
def validate_question(question: str) -> bool:
    return len(question.strip()) > 3


ERROR_MESSAGES = {
    400: "The request was invalid. Please check your question or configuration.",
    401: "Authentication failed. Please check the API configuration.",
    403: "The AI service denied the request due to insufficient permissions.",
    404: "The requested AI model or resource was not found.",
    408: "The request timed out. Please try again.",
    413: "The request was too large for the AI service. Try a shorter question.",
    429: "The AI service rate limit has been reached. Please wait a minute and try again.",
    500: "The AI service encountered an internal error. Please try again later.",
    502: "The AI service gateway encountered an error. Please try again later.",
    503: "The AI service is temporarily unavailable. Please try again later.",
    504: "The AI service took too long to respond. Please try again later.",
}


def handle_api_error(e: Exception) -> str:
    code = getattr(e, "status_code", None)
    if code is None:
        code = getattr(getattr(e, "response", None), "status_code", None)

    if code in ERROR_MESSAGES:
        return ERROR_MESSAGES[code]

    text = str(e).upper()
    if "RATE_LIMIT" in text or "RESOURCE_EXHAUSTED" in text:
        return ERROR_MESSAGES[429]
    if "TIMEOUT" in text or "DEADLINE_EXCEEDED" in text:
        return ERROR_MESSAGES[408]
    if "UNAUTHENTICATED" in text or "INVALID_API_KEY" in text:
        return ERROR_MESSAGES[401]

    print(f"Unexpected error: {e}")
    return "Something went wrong while processing your question."


# ----------------------------------------------------------------------
# 4. Running the graph
# ----------------------------------------------------------------------
# After a node finishes, we show what is happening NEXT.
STATUS_AFTER = {
    "summary": "🧭 Planning how to answer...",
    "rag_entry": "🔎 Searching the knowledge bases...",
    "generator": "✅ Checking the answer against the documents...",
    "retry": "🔄 Improving the answer once more...",
}


def next_step_label(state: dict):
    trace = state.get("trace_log") or []
    if not trace:
        return None

    last_node = trace[-1].get("node")

    if last_node == "planner":
        if state.get("mode") == "RAG":
            return "🔎 Searching the knowledge bases..."
        return "💬 Writing the answer..."

    return STATUS_AFTER.get(last_node)


def run_graph(question: str, status) -> dict:
    final_state = None
    config = {"configurable": {"thread_id": st.session_state.thread_id}}

    # The graph saves the conversation itself, under this thread_id.
    # stream_mode="values" gives the full state after every step.
    for state in graph.stream(
        build_turn_input(question),
        config=config,
        stream_mode="values"
    ):
        final_state = state
        label = next_step_label(state)
        if label:
            status.update(label=label)

    return final_state or {}


# ----------------------------------------------------------------------
# 5. "How this answer was produced"
# ----------------------------------------------------------------------
def extract_details(state: dict) -> dict:
    tasks = []
    for task in state.get("tasks", []) or []:
        domain = getattr(task, "domain", None) or task.get("domain")
        query = getattr(task, "query", None) or task.get("query")
        tasks.append((domain, query))

    rewrites = [
        (entry.get("old_query"), entry.get("new_query"))
        for entry in state.get("node_trace", []) or []
        if entry.get("node") == "query_rewrite"
    ]

    return {
        "mode": state.get("mode", ""),
        "tasks": tasks,
        "rewrites": rewrites,
        "confidence": state.get("confidence", 0.0),
        "retries": state.get("retries", 0),
    }


def render_details(details: dict):
    mode = details.get("mode")
    if not mode:
        return

    with st.expander("🔍 How this answer was produced"):
        if mode == "RAG":
            st.markdown("**Route:** searched company documents")
            for domain, query in details["tasks"]:
                st.markdown(f"- **{domain}** → {query}")
            for old_query, new_query in details.get("rewrites", []):
                st.markdown(f"- 🔄 Search improved: *{old_query}* → *{new_query}*")
            st.caption(
                f"Evaluator confidence: {details['confidence']:.2f} • "
                f"Retries used: {details['retries']}"
            )
        elif mode == "DIRECT":
            st.markdown("**Route:** answered directly (no document search)")
        else:
            st.markdown("**Route:** outside the supported topics")


# ----------------------------------------------------------------------
# 6. Conversation id and saved messages
# ----------------------------------------------------------------------
def get_thread_id() -> str:
    # The conversation id lives in the page address (?chat=...), so a
    # refresh or a bookmark returns to the same conversation.
    thread_id = st.query_params.get("chat")
    if not thread_id:
        thread_id = str(uuid.uuid4())
        st.query_params["chat"] = thread_id
    return thread_id


def load_saved_messages(thread_id: str) -> list:
    config = {"configurable": {"thread_id": thread_id}}
    saved = graph.get_state(config).values.get("messages", [])
    return [
        {
            "role": "user" if message.type == "human" else "assistant",
            "content": message.content,
            "details": None,
        }
        for message in saved
    ]


st.session_state.thread_id = get_thread_id()

if "messages" not in st.session_state:
    # What the screen shows. After a refresh, the recent saved messages return.
    st.session_state.messages = load_saved_messages(st.session_state.thread_id)


# ----------------------------------------------------------------------
# 7. Page layout
# ----------------------------------------------------------------------
st.title("📄 Enterprise Policy Assistant")

st.markdown(
    "Welcome! I'm your policy assistant. "
    "Ask me about HR, Finance or IT policies "
    "and I'll find the relevant information."
)

with st.expander("🔒 Before you start - please read our usage guidelines"):
    st.markdown(
        """
**Please keep these guidelines in mind:**

- 📄 Ask questions related to HR, Finance or IT policies.
- 🔒 **Do not enter personal or sensitive information** such as passwords,
bank details, employee IDs, or other confidential information.
- 💬 Ask clear and specific questions for better answers.
- 🤖 Answers are based on the company policy documents.
- ⚠️ If the information is not available in the documents, I'll let you know.
"""
    )

with st.sidebar:
    st.header("⚙️ Assistant")

    st.subheader("📚 Knowledge bases")
    st.caption("👥 HR – HR.pdf")
    st.caption("💰 Finance – FINANCE.pdf")
    st.caption("💻 IT – IT.pdf")

    st.divider()

    st.subheader("💡 Try asking")
    st.caption("• What is the travel reimbursement policy?")
    st.caption("• How do I request a new laptop, and who approves the cost?")

    st.divider()

    st.subheader("💾 Memory")
    st.caption(f"Conversation: {st.session_state.thread_id[:8]}")
    st.caption("Bookmark this page to continue this conversation later.")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.query_params["chat"] = str(uuid.uuid4())
        st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg.get("details"):
            render_details(msg["details"])

if question := st.chat_input("💬 Ask a question about HR, Finance or IT..."):

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        start_time = time.time()
        details = None

        if not validate_question(question):
            answer = "Please ask a valid question."
        else:
            status = st.status("📝 Reading the conversation...", expanded=False)
            try:
                final_state = run_graph(question, status)
                answer = final_state.get("answer") or (
                    "Something went wrong generating the answer."
                )
                details = extract_details(final_state)
                status.update(label="Done", state="complete")
            except Exception as e:
                answer = handle_api_error(e)
                status.update(label="Something went wrong", state="error")

        if time.time() - start_time > 15:
            st.caption("⏱️ This response took a little longer than usual.")

        st.write(answer)
        if details:
            render_details(details)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "details": details}
    )

st.divider()
st.caption(
    "📄 Enterprise Policy Assistant • "
    "Please do not enter personal or sensitive information."
)