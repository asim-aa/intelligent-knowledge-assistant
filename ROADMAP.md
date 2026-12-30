# Roadmap

> **This file is the plan, not the result.** In this application, 5 of the 23
> curriculum concepts are **built** (Phases 1 and 2), and none is **completed** until its
> knowledge check is passed. Order and scope are provisional and are revised at each review.

What each concept means, and how we will learn and check it, is in the
[Master Learning Guide](docs/MASTER_LEARNING_GUIDE.md). What is finished is in
[PROGRESS.md](PROGRESS.md).

## Reading the tables

- **Prior experience** means something done in the separate learning repo
  `rag-from-scratch`. It is a reference only. It is not part of this application,
  and its code will be re-written here, not imported.
- **This project** is the status inside `knowledge-assistant`. **Built** means
  coded and tested, with the knowledge check still pending.

## Phases

Each phase has one study guide in `docs/lessons/`, created when we reach the phase.

| Phase | Theme | Study guide | Status |
|---|---|---|---|
| 0 | Engineering foundations: uv, src layout, Git, pytest | [PHASE_00_ENGINEERING_FOUNDATIONS.md](docs/lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) | Built |
| 1 | LLM fundamentals: LLM API, tokens, context windows | [PHASE_01_LLM_FUNDAMENTALS.md](docs/lessons/PHASE_01_LLM_FUNDAMENTALS.md) | Built |
| 2 | Semantic search: embeddings, SQLite baseline, then PostgreSQL with pgvector | [PHASE_02_SEMANTIC_SEARCH.md](docs/lessons/PHASE_02_SEMANTIC_SEARCH.md) | Built |
| 3 | RAG: chunking, RAG pipeline, hybrid search, reranking, FastAPI | `PHASE_03_RAG.md` | Planned |
| 4 | Database tools: structured outputs, function calling, safe Text-to-SQL | `PHASE_04_DATABASE_TOOLS.md` | Planned |
| 5 | AI agents: loops, agents, workflows, LangGraph, LangChain, MCP, memory | `PHASE_05_AI_AGENTS.md` | Planned |
| 6 | Evaluation: LLM evaluations, RAGAS, MLflow experiment tracking | `PHASE_06_EVALUATION.md` | Planned |
| 7 | Reliability: guardrails, observability with MLflow tracing | `PHASE_07_RELIABILITY.md` | Planned |
| 8 | Deployment: LLMOps, Docker, GitHub Actions, hosting | `PHASE_08_DEPLOYMENT.md` | Planned |
| Later | Ollama as a second model provider, behind a provider interface | Not decided | Planned |

These phases replace the first provisional list. The concepts did not change, but several moved
to a different phase number.

## The 23 curriculum concepts

| # | Concept | Phase | This project | Prior experience in `rag-from-scratch` |
|---|---|---|---|---|
| 1 | Tokens | 1 | **Built** | Lab only: tokenizer inspection (`labs/01_llm_fundamentals/tokens.py`) |
| 2 | Context windows | 1 | **Built** | Lab only: embedding limit and Ollama window (`context_windows.py`) |
| 3 | Embeddings | 2 | **Built** | Yes: OpenAI `text-embedding-3-small` stored per row (`vectorize_data.py`) |
| 4 | Vector databases | 2 | **Built** | Partial: vectors as JSON in SQLite, no index. No pgvector |
| 5 | Semantic search | 2 | **Built** | Yes: hand-written cosine, brute-force top-4 (`rag/chat.py`) |
| 6 | Chunking | 3 | Planned | None: each task is a single short row |
| 7 | RAG | 3 | Planned | Yes: retrieve, augment, generate behind `POST /chat` |
| 8 | Hybrid search | 3 | Planned | Partial: SQL filters plus vector search, in the eval lab only |
| 9 | Reranking | 3 | Planned | None |
| 10 | Loop engineering | 5 | Planned | Partial: bounded tool loop with a step limit (`orchestration.py`, `agentic`) |
| 11 | Structured outputs | 4 | Planned | None |
| 12 | Function calling | 4 | Planned | Partial: toy tools in agent and MCP demos, Ollama tool calls in the lab |
| 13 | AI agents | 5 | Planned | Partial: LangChain `create_agent` with toy tools (`agent/my_agent.py`) |
| 14 | Agentic workflows | 5 | Planned | Partial: sequential, conditional and agentic patterns (lab) |
| 15 | LangGraph | 5 | Planned | None |
| 16 | LangChain | 5 | Planned | Partial: `ChatOpenAI`, `OpenAIEmbeddings`, `create_agent` |
| 17 | MCP | 5 | Planned | Partial: FastMCP server and client with toy tools |
| 18 | Agent memory | 5 | Planned | None: each request is stateless |
| 19 | LLM evaluations | 6 | Planned | Partial: 15-case keyword-graded harness (`labs/02_evals/eval_rag.py`) |
| 20 | RAGAS | 6 | Planned | None |
| 21 | Guardrails | 7 | Planned | Minimal: a prompt-injection instruction and one test case; no enforcement layer |
| 22 | LLM observability | 7 | Planned | Partial: MLflow tracing (`utils/mlflow_utils.py`) |
| 23 | LLMOps | 8 | Planned | None |

"Partial" and "Lab only" mean a learning-level demonstration, not production-grade work.
"None" means nothing was built.

## Retained engineering and infrastructure topics

| Topic | Phase | This project | Prior experience |
|---|---|---|---|
| Git | 0 | **In use** | Yes: history of small, described commits |
| Pytest | 0 | **In use**: 26 tests | None in the old repo |
| PostgreSQL | 2, 4 | **In use** (optional) for search. Analytics planned | Installed locally and running; not used by the old repo |
| pgvector | 2 | **In use** (optional) | Installed locally; not used by the old repo |
| Safe Text-to-SQL | 4 | Planned | None (the old eval lab used hand-written SQL filters) |
| MLflow | 6, 7 | Planned | Tracing and eval-score logging in the old repo |
| FastAPI | 3 | Planned | Yes: `POST /chat` with validation and 503 mapping |
| Docker | 8 | Planned | None. Installed locally, daemon not running |
| GitHub Actions | 8 | Planned | None |
| Deployment | 8 | Planned | None |

## Decisions already taken (provisional)

1. OpenAI is used first. Ollama comes later, behind a provider interface.
2. SQLite and brute-force cosine search are the baseline before PostgreSQL and pgvector.
3. `rag-from-scratch` stays a standalone learning project.

## Known gaps carried over from `rag-from-scratch`

No tests, no score threshold, no metadata filtering in the live API, no counting or
aggregation, no chunking, no authentication, and provider clients created at import
time. These shape the plan above.
