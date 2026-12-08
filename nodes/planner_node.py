from langchain_core.messages import HumanMessage
from llms.llm_clients import planner_llm
from prompts.planner_prompt import PLANNER_PROMPT
from schemas.structured_schemas import PlannerOutput, Task
from states.parent_state import ParentState

structured_planner = planner_llm.with_structured_output(PlannerOutput)


def planner_node(state: ParentState):
    result = structured_planner.invoke(
        [
            ("system", PLANNER_PROMPT),
            (
                "human",
                f"Conversation Summary: {state['conversation_summary']}\n"
                f"Current Question: {state['question']}\n",
            ),
        ]
    )

    mode = result.mode
    tasks = result.tasks

    if mode == "RAG" and not tasks:
        tasks = [
            Task(domain=domain, query=state["question"])
            for domain in ("HR", "FINANCE", "IT")
        ]

    return {
        "mode": mode,
        "tasks": tasks,
        "messages": [HumanMessage(content=state["question"])],
        "trace_log": [
            {
                "node": "planner",
                "mode": mode,
                "task_count": len(tasks),
            }
        ],
    }