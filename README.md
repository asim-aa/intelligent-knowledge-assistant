# Intelligent Knowledge & Analytics Assistant

A learning project: an assistant that answers questions over knowledge
(retrieval-augmented generation) and over structured data (analytics).

It is built step by step, one milestone at a time. It grows out of the earlier,
separate learning repo `rag-from-scratch`, which stays unchanged as a reference.

## Status

**Phases 0 (engineering foundations), 1 (LLM fundamentals) and 2 (semantic search): built.**
Their knowledge checks are pending, and Phase 2 has not yet been run with real embeddings.

| Exists now | Does not exist yet |
|---|---|
| `ask()`: a question in, an OpenAI answer out | Answers from your documents (RAG) |
| Token counts, cost and a size limit per call | Database tools and agents |
| Search by meaning, on SQLite or PostgreSQL | Evaluations, guardrails, tracing |
| 26 automated tests that need no API key | API, UI, CI, Docker, deployment |

[ROADMAP.md](ROADMAP.md) is a plan, not a list of features. 5 of the 23 curriculum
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

To search the sample passages by meaning (small paid calls):

```bash
uv run --env-file .env python -m knowledge_assistant.search index
uv run --env-file .env python -m knowledge_assistant.search "My parcel turned up smashed"
```

## Documents

**Start here:** the [Master Learning Guide](docs/MASTER_LEARNING_GUIDE.md) explains the whole
project, the target architecture and all 23 concepts.

| Document | What it tells you |
|---|---|
| [ROADMAP.md](ROADMAP.md) | What is planned, and in which phase |
| [PROGRESS.md](PROGRESS.md) | What is finished, with evidence, and assessment status |
| [ARCHITECTURE.md](ARCHITECTURE.md) | How the code is organised now, and where it is heading |
| [Phase 0 study guide](docs/lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) | Packages, environments, uv, Git, pytest |
| [Phase 1 study guide](docs/lessons/PHASE_01_LLM_FUNDAMENTALS.md) | LLM APIs, tokens, context windows |
| [Phase 2 study guide](docs/lessons/PHASE_02_SEMANTIC_SEARCH.md) | Embeddings, vector databases, semantic search |

There is one study guide per phase in `docs/lessons/`. Later guides are added when we reach them.
