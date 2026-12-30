# Architecture

## Current (Milestone 0.2)

```
intelligent-knowledge-assistant/
├── src/knowledge_assistant/__init__.py   the package (only a version string)
├── tests/test_smoke.py                   checks the package imports
├── pyproject.toml                        metadata, dependencies, tool settings
├── uv.lock                               exact resolved versions
└── .python-version                       Python 3.12
```

There is no runtime behaviour. The package has no dependencies. Only pytest is
installed, as a development tool.

## Intended direction (not built)

Each concern gets its own module inside `knowledge_assistant`, so it can change
without touching the others:

| Planned module | Responsibility |
|---|---|
| config | Settings and secrets from the environment |
| llm / embeddings | Model providers behind one interface (OpenAI first, Ollama later) |
| store | Persistence and vector search (SQLite brute force, later pgvector) |
| retrieval / rag | Retrieve, build the prompt, generate |
| analytics / agents | SQL tools and tool-choosing agents |
| evals | Measure retrieval and answer quality |
| api | HTTP interface |

Module names are provisional. Dependencies are added only when a milestone needs them.
