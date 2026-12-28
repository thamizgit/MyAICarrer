# My AI Career: Python and LLM apps

Learning path: Python basics, then building AI features with existing models (Gemini API). Progress is tracked in `LEARNING.md`.

## Layout

| Folder | What is in it |
|---|---|
| `01-python-basics/` | Lessons 01-13: Python fundamentals, files, JSON, modules, etc. |
| `02-llm-apps/` | Lessons 14-33: prompts, structured output, embeddings, RAG, tools, evaluation, cost, caching, guardrails. Also the shared modules (`helpers`, `faq`, `rag_core`, `eval_cases`, `guards`) |
| `03-support-bot/` | The finished shop support bot as an HTTP API: `pipeline.py` (guards + cache + RAG + log), `server.py` (FastAPI), `client_test.py` |

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the repo root containing `GEMINI_API_KEY=...` (never commit it).

## Running

Lesson scripts: run from the `02-llm-apps` folder.

```
cd 02-llm-apps
..\.venv\Scripts\python.exe 27_evaluation.py
```

Support bot API:

```
cd 03-support-bot
..\.venv\Scripts\python.exe -m uvicorn server:app --port 8000
```

In a second terminal: `..\.venv\Scripts\python.exe client_test.py`
