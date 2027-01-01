# Intelligent Knowledge & Analytics Assistant

A learning project: an assistant that answers questions over knowledge
(retrieval-augmented generation) and over structured data (analytics).

It is built step by step, one milestone at a time. It grows out of the earlier,
separate learning repo `rag-from-scratch`, which stays unchanged as a reference.

## Status

**Phases 0 (engineering foundations), 1 (LLM fundamentals), 2 (semantic search) and 3 (RAG): built.**
Phases 2 and 3 have not yet been run with the real models.

| Exists now | Does not exist yet |
|---|---|
| Answers from your documents, with sources (RAG) | Database tools and agents |
| Search by meaning and keyword, on SQLite or PostgreSQL | Evaluations, guardrails, tracing |
| An HTTP API for use on your own computer | Login, user interface |
| 72 automated tests that need no API key | CI, Docker, deployment |

[ROADMAP.md](ROADMAP.md) is a plan, not a list of features. 9 of the 23 curriculum
concepts are built, and the rest are Planned.

## Provisional decisions

- OpenAI first; Ollama (local models) is introduced later.
- SQLite with brute-force vector search is the default; PostgreSQL with pgvector is optional.
- `rag-from-scratch` stays a standalone learning project.

## Quick start

Requires [uv](https://docs.astral.sh/uv/). Python 3.12 is pinned in `.python-version`.

```bash
uv sync            # create .venv and install locked dependencies
uv run pytest      # run the tests (free, no API key needed)
```

To ask the model a question, copy `.env.example` to `.env`, add your OpenAI key, then run the
command below. It makes one small paid call.

```bash
uv run --env-file .env python -m knowledge_assistant.llm "In one sentence, what is an API key?"
```

To ask about the sample documents (small paid calls), index them once, then ask:

```bash
uv run --env-file .env python -m knowledge_assistant.search index
uv run --env-file .env python -m knowledge_assistant.rag "My parcel turned up smashed. What now?"
```

Or start the HTTP API, and open http://127.0.0.1:8000/docs:

```bash
uv run --env-file .env uvicorn knowledge_assistant.api:app
```

## Documents

**Start here:** the [Master Learning Guide](docs/MASTER_LEARNING_GUIDE.md) explains the whole
project, the target architecture and all 23 concepts.

| Document | What it tells you |
|---|---|
| [Glossary](docs/GLOSSARY.md) | Every term in a sentence or two, A to Z |
| [ROADMAP.md](ROADMAP.md) | What is planned, and in which phase |
| [ARCHITECTURE.md](ARCHITECTURE.md) | How the code is organised now, and where it is heading |
| [Phase 0 study guide](docs/lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) | Packages, environments, uv, Git, pytest |
| [Phase 1 study guide](docs/lessons/PHASE_01_LLM_FUNDAMENTALS.md) | LLM APIs, tokens, context windows |
| [Phase 2 study guide](docs/lessons/PHASE_02_SEMANTIC_SEARCH.md) | Embeddings, vector databases, semantic search |
| [Phase 3 study guide](docs/lessons/PHASE_03_RAG.md) | Chunking, hybrid search, reranking, RAG, FastAPI |

There is one study guide per phase in `docs/lessons/`. Later guides are added when we reach them.
