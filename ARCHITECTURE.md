# Architecture

How the code is organised today, and where it is heading. The full target diagram is in the
[Master Learning Guide](docs/MASTER_LEARNING_GUIDE.md#the-intended-architecture).

## Current (Phases 0 to 2)

```
intelligent-knowledge-assistant/
├── src/knowledge_assistant/
│   ├── llm.py                ask(): question in, OpenAI text out
│   ├── tokens.py             token counts, cost, and the input limit
│   ├── embeddings.py         embed() and cosine similarity
│   ├── store.py              SQLiteStore and PostgresStore
│   └── search.py             index the passages, then search them by meaning
├── data/                     sample passages and test questions (invented)
├── tests/                    26 free tests, no network calls to OpenAI
├── benchmarks/               times both stores on made-up vectors
├── docs/MASTER_LEARNING_GUIDE.md   the whole journey and target architecture
├── docs/lessons/PHASE_XX_*.md      one study guide per phase
└── pyproject.toml, uv.lock, .python-version
```

Two separate capabilities exist, and Phase 3 joins them:

- **Ask:** `llm.py` checks the question's size with `tokens.py`, then calls the model.
- **Search:** `search.py` embeds the question and asks a store for the closest passages.

Settings come from the environment: `OPENAI_API_KEY`, optional `OPENAI_MODEL` (default
`gpt-6-luna`), and optional `DATABASE_URL` (PostgreSQL instead of a local SQLite file). OpenAI
clients are created inside functions, not at import. Runtime dependencies: `openai`, `tiktoken` and
`psycopg`.

## Intended direction (not built)

Each concern gets its own module inside `knowledge_assistant`, so it can change
without touching the others:

| Planned module | Responsibility | Phase |
|---|---|---|
| config | Settings and secrets from the environment | When settings outgrow `llm.py` |
| llm / embeddings | Model providers behind one interface (OpenAI first, Ollama later). The OpenAI versions exist, the shared interface does not | Later |
| rag | Retrieve, build the prompt, generate | 3 |
| api | HTTP interface | 3 |
| analytics | Safe, read-only SQL tools | 4 |
| agents | Loops, workflows, tool choice and memory | 5 |
| evals | Measure retrieval and answer quality | 6 |
| guardrails / tracing | Block unsafe input, output and actions, and record each step | 7 |

Module names are provisional. Dependencies are added only when a phase needs them.
