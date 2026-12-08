# Enterprise Policy Assistant

A multi-agent RAG assistant that answers HR, Finance and IT policy questions from PDF documents. Built with LangGraph, Groq models, Gemini embeddings and Streamlit.

## What it does

- Routes each question: answer directly, search the documents, or politely decline if it is off topic.
- Splits a document question into tasks (one per domain: HR, Finance, IT) and searches them in parallel.
- Checks the search results, rewrites a weak query, and tries once more.
- Writes an answer with page citations, checks it against the documents, and shows a safe message if it cannot be verified.
- Remembers the conversation, so follow-up questions work.

## How it works

```
Question -> Summary of the chat so far -> Planner
   Planner -> Direct answer
   Planner -> Off-topic reply
   Planner -> Document search (one research agent per domain, in parallel)
              -> Generator -> Evaluator -> Answer (or one retry)
```

## Tech stack

- LangGraph and LangChain for the agent graph
- Groq (open models) for planning, answering and checking
- Google Gemini embeddings and Chroma for the document search, with BM25 and a reranker
- Streamlit for the chat page
- SQLite for saved conversations

## Project structure

```
streamlit_app.py     the chat page
config.py            keys and paths
graph/               the main graph and routing
states/              shared state
nodes/               planner, generator, evaluator, summary and others
subgraphs/research/  research agent, result grader, query rewrite
tools/               one search tool per domain
retrievers/          hybrid search and reranking per domain
knowledge_base/      builds the document databases from the PDFs
llms/                model clients
prompts/             prompts for each step
schemas/             structured output models
workers/             starts one research task per domain
docs/                HR.pdf, FINANCE.pdf, IT.pdf
```

## Run it locally

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
   On Mac or Linux, use `source .venv/bin/activate`.
3. Install the packages:
   ```
   pip install -r requirements.txt
   ```
4. Create a file named `.env` in the project root with your keys (see below).
5. Put your PDFs in `docs/` and name them exactly `HR.pdf`, `FINANCE.pdf` and `IT.pdf`.
6. Start the app:
   ```
   streamlit run streamlit_app.py
   ```

## Keys

```
GROQ_API_KEY_1=
GROQ_API_KEY_2=
GROQ_API_KEY_3=
GROQ_API_KEY_4=
GROQ_API_KEY_5=
GEMINI_API_KEY_HR=
GEMINI_API_KEY_FINANCE=
GEMINI_API_KEY_IT=
```

The `.env` file is never committed. Do not upload it to GitHub.

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. On share.streamlit.io, choose Create app, pick this repository, and set the main file to `streamlit_app.py`.
3. In Advanced settings, paste the keys above into Secrets, in this form:
   ```
   GROQ_API_KEY_1 = "your-key"
   ```
4. Deploy and watch the logs under Manage app.

## Notes

- The first start builds the document databases. This takes a few minutes and is repeated after the app sleeps or restarts.
- Saved conversations live in a local `checkpoints.db` file, which is not in the repository. On Streamlit Cloud it resets when the app restarts.
- File names are case sensitive on Linux, so the PDF names must match exactly.
- Please do not enter personal or sensitive information in the chat.
