# Roadmap

> **Every concept and phase below is a plan.** In this application, all 23
> curriculum concepts are **Planned** and none is implemented. Order and scope are
> provisional and are revised at each review.

## Reading the tables

- **Prior experience** means something done in the separate learning repo
  `rag-from-scratch`. It is a reference only. It is not part of this application,
  and its code will be re-written here, not imported.
- **This project** is the status inside `knowledge-assistant`. Today that is
  **Planned** for all 23 concepts.

## Phases

| Phase | Theme | Status |
|---|---|---|
| 0 | Engineering foundation (uv, src layout, pytest, Git) | Milestone 0.2 done |
| 1 | Model basics: config, OpenAI client, tokens, context windows | Planned |
| 2 | Storage and retrieval baseline: SQLite, embeddings, brute-force semantic search | Planned |
| 3 | RAG pipeline: chunking, prompt building, generation, FastAPI endpoint | Planned |
| 4 | Retrieval quality: hybrid search, reranking, PostgreSQL + pgvector | Planned |
| 5 | Evaluation: LLM evals, RAGAS, MLflow experiment tracking | Planned |
| 6 | Tools and structure: structured outputs, function calling, safe Text-to-SQL, MCP | Planned |
| 7 | Agents: loop engineering, agents, agentic workflows, LangChain, LangGraph, memory | Planned |
| 8 | Production: guardrails, observability, LLMOps, Docker, GitHub Actions, deployment | Planned |
| Later | Ollama as a second model provider, behind a provider interface | Planned |

## The 23 curriculum concepts

| # | Concept | Phase | This project | Prior experience in `rag-from-scratch` |
|---|---|---|---|---|
| 1 | Tokens | 1 | Planned | Lab only: tokenizer inspection (`labs/01_llm_fundamentals/tokens.py`) |
| 2 | Context windows | 1 | Planned | Lab only: embedding limit and Ollama window (`context_windows.py`) |
| 3 | Embeddings | 2 | Planned | Yes: OpenAI `text-embedding-3-small` stored per row (`vectorize_data.py`) |
| 4 | Vector databases | 2, 4 | Planned | Partial: vectors as JSON in SQLite, no index. No pgvector |
| 5 | Semantic search | 2 | Planned | Yes: hand-written cosine, brute-force top-4 (`rag/chat.py`) |
| 6 | Chunking | 3 | Planned | None: each task is a single short row |
| 7 | RAG | 3 | Planned | Yes: retrieve, augment, generate behind `POST /chat` |
| 8 | Hybrid search | 4 | Planned | Partial: SQL filters plus vector search, in the eval lab only |
| 9 | Reranking | 4 | Planned | None |
| 10 | Loop engineering | 7 | Planned | Partial: bounded tool loop with a step limit (`orchestration.py`, `agentic`) |
| 11 | Structured outputs | 6 | Planned | None |
| 12 | Function calling | 6 | Planned | Partial: toy tools in agent and MCP demos, Ollama tool calls in the lab |
| 13 | AI agents | 7 | Planned | Partial: LangChain `create_agent` with toy tools (`agent/my_agent.py`) |
| 14 | Agentic workflows | 7 | Planned | Partial: sequential, conditional and agentic patterns (lab) |
| 15 | LangGraph | 7 | Planned | None |
| 16 | LangChain | 7 | Planned | Partial: `ChatOpenAI`, `OpenAIEmbeddings`, `create_agent` |
| 17 | MCP | 6 | Planned | Partial: FastMCP server and client with toy tools |
| 18 | Agent memory | 7 | Planned | None: each request is stateless |
| 19 | LLM evaluations | 5 | Planned | Partial: 15-case keyword-graded harness (`labs/02_evals/eval_rag.py`) |
| 20 | RAGAS | 5 | Planned | None |
| 21 | Guardrails | 8 | Planned | Minimal: a prompt-injection instruction and one test case; no enforcement layer |
| 22 | LLM observability | 8 | Planned | Partial: MLflow tracing (`utils/mlflow_utils.py`) |
| 23 | LLMOps | 8 | Planned | None |

"Partial" and "Lab only" mean a learning-level demonstration, not production-grade work.
"None" means nothing was built.

## Retained engineering and infrastructure topics

| Topic | Phase | This project | Prior experience |
|---|---|---|---|
| PostgreSQL | 4 | Planned | Installed locally and running; not used by the old repo |
| pgvector | 4 | Planned | Installed locally; not used by the old repo |
| Safe Text-to-SQL | 6 | Planned | None (the old eval lab used hand-written SQL filters) |
| MLflow | 5, 8 | Planned | Tracing and eval-score logging in the old repo |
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
