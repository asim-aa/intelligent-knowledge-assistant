# Architecture

How the code is organised today, and where it is heading. The full target diagram is in the
[Master Learning Guide](docs/MASTER_LEARNING_GUIDE.md#the-intended-architecture).

## Current (Phases 0 to 3)

```
intelligent-knowledge-assistant/
├── src/knowledge_assistant/
│   ├── llm.py                ask(): question in, OpenAI text out
│   ├── tokens.py             token counts, cost, and the input limit
│   ├── embeddings.py         embed() and cosine similarity
│   ├── chunking.py           split documents into chunks
│   ├── store.py              SQLiteStore and PostgresStore
│   ├── search.py             index; semantic, keyword and hybrid search; reranking
│   ├── rag.py                answer(): search, build the prompt, answer with sources
│   └── api.py                POST /ask over HTTP
├── data/                     sample documents and test questions (invented)
├── tests/                    72 free tests, no network calls to OpenAI
├── benchmarks/               times both stores on made-up vectors
├── docs/MASTER_LEARNING_GUIDE.md   the whole journey and target architecture
├── docs/GLOSSARY.md         every term, A to Z
├── docs/lessons/PHASE_XX_*.md      one study guide per phase
└── pyproject.toml, uv.lock, .python-version
```

Each part uses the one below it:

- **API:** `api.py` turns an HTTP request into a call to `rag.py`, and errors into status codes.
- **RAG:** `rag.py` searches, builds the prompt, and returns the answer with the sources it cites.
- **Search:** `search.py` asks a store for matches by meaning and by keyword, and merges them.
- **Ask:** `llm.py` checks the prompt's size with `tokens.py`, then calls the model.

Settings come from the environment: `OPENAI_API_KEY`, optional `OPENAI_MODEL` (default
`gpt-6-luna`), and optional `DATABASE_URL` (PostgreSQL instead of a local SQLite file). OpenAI
clients are created inside functions, not at import. Runtime dependencies: `openai`, `tiktoken`,
`psycopg`, `fastapi` and `uvicorn`.

## Intended direction (not built)

Each concern gets its own module inside `knowledge_assistant`, so it can change
without touching the others:

| Planned module | Responsibility | Phase |
|---|---|---|
| config | Settings and secrets from the environment | When settings outgrow `llm.py` |
| llm / embeddings | Model providers behind one interface (OpenAI first, Ollama later). The OpenAI versions exist, the shared interface does not | Later |
| analytics | Safe, read-only SQL tools | 4 |
| agents | Loops, workflows, tool choice and memory | 5 |
| evals | Measure retrieval and answer quality | 6 |
| guardrails / tracing | Block unsafe input, output and actions, and record each step | 7 |

Module names are provisional. Dependencies are added only when a phase needs them.
