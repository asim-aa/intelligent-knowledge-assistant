# Architecture

How the code is organised today, and where it is heading. The full target diagram is in the
[Master Learning Guide](docs/MASTER_LEARNING_GUIDE.md#the-intended-architecture).

## Current (Phase 0, and Phase 1.1)

```
intelligent-knowledge-assistant/
├── src/knowledge_assistant/__init__.py   the package (a version string)
├── src/knowledge_assistant/llm.py        ask(): question in, OpenAI text out (Phase 1.1)
├── tests/test_smoke.py                   checks the package imports
├── tests/test_llm.py                     mocked tests for llm.py (no network)
├── docs/MASTER_LEARNING_GUIDE.md         the whole journey and target architecture
├── docs/lessons/PHASE_XX_*.md            one study guide per phase
├── pyproject.toml                        metadata, dependencies, tool settings
├── uv.lock                               exact resolved versions
└── .python-version                       Python 3.12
```

One runtime capability exists: `llm.ask()` sends a single question to an OpenAI model and
returns the text. It has no retrieval, memory or tools. The only runtime dependency is
`openai`. The key comes from `OPENAI_API_KEY`; the model from an argument, `OPENAI_MODEL`,
or `gpt-4.1-mini`. The client is created inside the function, not at import.

## Intended direction (not built)

Each concern gets its own module inside `knowledge_assistant`, so it can change
without touching the others:

| Planned module | Responsibility | Phase |
|---|---|---|
| config | Settings and secrets from the environment | When settings outgrow `llm.py` |
| llm / embeddings | Model providers behind one interface (OpenAI first, Ollama later). `llm.py` exists, the rest does not | 1, 2 |
| store | Persistence and vector search (SQLite brute force, later pgvector) | 2 |
| retrieval / rag | Retrieve, build the prompt, generate | 3 |
| api | HTTP interface | 3 |
| analytics | Safe, read-only SQL tools | 4 |
| agents | Loops, workflows, tool choice and memory | 5 |
| evals | Measure retrieval and answer quality | 6 |
| guardrails / tracing | Block unsafe input, output and actions, and record each step | 7 |

Module names are provisional. Dependencies are added only when a phase needs them.
