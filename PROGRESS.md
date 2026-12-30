# Progress

What is actually finished, with evidence. Plans are in [ROADMAP.md](ROADMAP.md), and the
explanation of every concept is in the
[Master Learning Guide](docs/MASTER_LEARNING_GUIDE.md).

| Phase | Status | Study guide |
|---|---|---|
| 0 Engineering foundations | Built, knowledge check pending | [Phase 0](docs/lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) |
| 1 LLM fundamentals | In progress: 1.1 of 3 built | [Phase 1](docs/lessons/PHASE_01_LLM_FUNDAMENTALS.md) |
| 2 to 8 | Not started | Created when we reach them |

Curriculum concepts completed: **0 of 23**.

## Phase 0: Engineering foundations (Milestone 0.2)

Status: **complete**, committed as `a126ce1`.

Done:
- [x] Local Git repository on branch `main`
- [x] Python 3.12 pinned (`.python-version`), managed with uv
- [x] `src/` layout package `knowledge_assistant`
- [x] `pyproject.toml` and `uv.lock`
- [x] pytest as a dev dependency, one import smoke test
- [x] `.gitignore` and secret-free `.env.example`
- [x] README, ROADMAP, PROGRESS, ARCHITECTURE, Lesson 00

Deliberately not done: AI libraries, LLM or RAG code, remote repository.

- [x] ROADMAP maps all 23 curriculum concepts to phases, all marked Planned
- [x] Smoke test run: 1 passed (milestone 0.2)

## Phase 1: LLM fundamentals

### 1.1 Basic LLM API integration (formerly Lesson 01)

Status: **built and run successfully**, committed.

- [x] OpenAI Python SDK added with `uv add openai`
- [x] `src/knowledge_assistant/llm.py`: `ask(question, model=None)` and a terminal demo
- [x] Model configurable (argument, `OPENAI_MODEL`, default `gpt-4.1-mini`)
- [x] Key read from `OPENAI_API_KEY` in the environment
- [x] `tests/test_llm.py`: 6 mocked tests, no network
- [x] Lesson written, now section 1.1 of the Phase 1 study guide
- [x] Real API call, run by the user (Claude made no paid calls)

Evidence from the user's own terminal on 2026-12-29:

- `uv run pytest -v`: 7 passed in 0.51s
- `ask("In one sentence, what is an API key?")` returned: "An API key is a unique code used to
  identify and authenticate a user or application accessing an API."


Not done on purpose: embeddings, retrieval, agents, structured outputs.

### 1.2 Tokens and 1.3 Context windows

Not started.

## Documentation restructure

Status: **done and approved**.

- [x] One study guide per phase. Lessons 00 and 01 moved into the Phase 0 and Phase 1 guides
- [x] `docs/MASTER_LEARNING_GUIDE.md` covers all 23 concepts and the target architecture
- [x] Roadmap phases renumbered to match the study guides

## Conceptual assessment

| Item | Status |
|---|---|
| Phase 0 knowledge check, formerly Lesson 00 (5 questions) | **Pending**: not yet answered or reviewed |
| Phase 1.1 knowledge check, formerly Lesson 01 (3 questions) | **Pending**: not yet answered or reviewed |

## Next

The two pending knowledge checks, then 1.2 Tokens.
