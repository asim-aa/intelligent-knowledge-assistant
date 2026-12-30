# Intelligent Knowledge & Analytics Assistant

A learning project: an assistant that answers questions over knowledge
(retrieval-augmented generation) and over structured data (analytics).

It is built step by step, one milestone at a time. It grows out of the earlier,
separate learning repo `rag-from-scratch`, which stays unchanged as a reference.

## Status

**Milestone 0.2 (project foundation): complete, committed locally.** Conceptual assessment: pending.

| Exists now | Does not exist yet |
|---|---|
| Python 3.12 + uv project, `src/` layout | Any LLM or embedding code |
| Package `knowledge_assistant` (importable) | Retrieval, RAG, agents, evals |
| pytest with one import smoke test | API, UI, database |
| Lockfile, `.gitignore`, `.env.example` | CI, Docker, deployment |

Everything in [ROADMAP.md](ROADMAP.md) is a plan, not a feature. All 23 curriculum concepts are Planned.

## Provisional decisions

- OpenAI first; Ollama (local models) is introduced later.
- SQLite with brute-force vector search first; pgvector comes after that baseline.
- `rag-from-scratch` stays a standalone learning project.

## Quick start

Requires [uv](https://docs.astral.sh/uv/). Python 3.12 is pinned in `.python-version`.

```bash
uv sync            # create .venv and install locked dependencies
uv run pytest      # run the tests
```

## Documents

- [ROADMAP.md](ROADMAP.md): planned milestones (not built)
- [PROGRESS.md](PROGRESS.md): what is actually done
- [ARCHITECTURE.md](ARCHITECTURE.md): current structure and intended direction
- [docs/lessons/00-engineering-foundations.md](docs/lessons/00-engineering-foundations.md)
