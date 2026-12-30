# Intelligent Knowledge & Analytics Assistant

A learning project: an assistant that answers questions over knowledge
(retrieval-augmented generation) and over structured data (analytics).

It is built step by step, one milestone at a time. It grows out of the earlier,
separate learning repo `rag-from-scratch`, which stays unchanged as a reference.

## Status

**Phase 0 (engineering foundations): built. Phase 1 (LLM fundamentals): in progress.**
Both knowledge checks are pending.

| Exists now | Does not exist yet |
|---|---|
| Python 3.12 + uv project, `src/` layout | Tokens and context window tools |
| `ask()`: a question in, an OpenAI answer out | Embeddings, retrieval, RAG |
| 7 automated tests that need no API key | Agents, database tools, evaluations |
| Lockfile, `.gitignore`, `.env.example` | API, UI, CI, Docker, deployment |

[ROADMAP.md](ROADMAP.md) is a plan, not a list of features. All 23 curriculum concepts are still
Planned.

## Provisional decisions

- OpenAI first; Ollama (local models) is introduced later.
- SQLite with brute-force vector search first; pgvector comes after that baseline.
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

## Documents

**Start here:** the [Master Learning Guide](docs/MASTER_LEARNING_GUIDE.md) explains the whole
project, the target architecture and all 23 concepts.

| Document | What it tells you |
|---|---|
| [ROADMAP.md](ROADMAP.md) | What is planned, and in which phase |
| [PROGRESS.md](PROGRESS.md) | What is finished, with evidence, and assessment status |
| [ARCHITECTURE.md](ARCHITECTURE.md) | How the code is organised now, and where it is heading |
| [Phase 0 study guide](docs/lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) | Packages, environments, uv, Git, pytest |
| [Phase 1 study guide](docs/lessons/PHASE_01_LLM_FUNDAMENTALS.md) | LLM APIs. Tokens and context windows follow |

There is one study guide per phase in `docs/lessons/`. Later guides are added when we reach them.
