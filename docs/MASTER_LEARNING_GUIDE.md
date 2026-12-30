# Master Learning Guide

The whole project and learning journey in one place: what we are building, the 23 AI
engineering concepts behind it, the order we learn them in, and how we check that you
understand them.

**How to use it.** Read this guide for the big picture. Read the phase guides in
[`docs/lessons/`](lessons/) for the actual teaching, code and exercises. See
[PROGRESS.md](../PROGRESS.md) for what is really finished.

**Contents**

1. [Where we are now](#where-we-are-now)
2. [The application vision](#the-application-vision)
3. [The intended architecture](#the-intended-architecture)
4. [How the application evolves](#how-the-application-evolves)
5. [How we learn each concept](#how-we-learn-each-concept)
6. [Who does what](#who-does-what)
7. [The 23 concepts](#the-23-concepts)
8. [Engineering topics around the AI](#engineering-topics-around-the-ai)
9. [Connections to your other projects](#connections-to-your-other-projects)
10. [Open decisions](#open-decisions)

## Where we are now

| | Completed | Planned |
|---|---|---|
| **Application** | `ask()` answers a question, with token limits and cost. `search` finds passages by meaning. Both run from the terminal | Everything else in this guide |
| **Phases** | Phases 0, 1 and 2 built | Phases 3 to 8 |
| **The 23 concepts** | 1 to 5 built, knowledge checks pending | 6 to 23 |
| **Engineering** | Git, uv, pytest with 26 tests, PostgreSQL with pgvector (optional) | Text-to-SQL, MLflow, FastAPI, Docker, GitHub Actions, deployment |
| **Knowledge checks** | None yet | Phase 0 (5 questions), Phase 1 (9) and Phase 2 (5) are pending |

Calling an LLM API is not one of the 23 concepts. It is the step all of them stand on.

A concept counts as **completed** only when its code is built, its tests pass, and you have
passed its knowledge check. Working in `rag-from-scratch` does not count as completed here.

## The application vision

**In one sentence:** you ask a question in plain language, and the assistant answers from your
documents, your database, or both, and shows where the answer came from.

| You ask | What the finished assistant should do |
|---|---|
| "What does our refund policy say about late returns?" | Search the documents, answer from the passages found, and cite them |
| "How many orders were late last month?" | Write a safe, read-only SQL query, run it, and show the query with the number |
| "Late orders went up. Does our policy explain why?" | Do both, then combine the results |
| "Who will win the election?" | Say that its sources do not cover this |

These are illustrations. The real documents and data are [not chosen yet](#open-decisions).

Four rules guide the design:

1. **Answer from evidence.** Every answer points to a passage or a query.
2. **The model proposes, code checks.** A model never gets unchecked access to data or tools.
3. **Admit not knowing.** "I don't have that" beats a confident guess.
4. **Measure, don't assume.** A change is better only if an evaluation says so.

## The intended architecture

Green with a solid border is **built**. Grey with a dashed border is **planned**.

```mermaid
flowchart TB
    U["You<br/>terminal"]

    subgraph SERVICE["Application service"]
        API["FastAPI<br/>Phase 3"]
        GIN["Input guardrails<br/>Phase 7"]
        AGENT["Agent loop<br/>LangChain and LangGraph<br/>Phase 5"]
        MEM["Agent memory<br/>Phase 5"]
        LLM["llm.py: ask()<br/>OpenAI API<br/>Phase 1"]
        GOUT["Output guardrails<br/>Phase 7"]
    end

    subgraph KNOWLEDGE["Knowledge: documents"]
        DOCS["Documents"]
        CHUNK["Chunking<br/>Phase 3"]
        EMB["Embeddings<br/>Phase 2"]
        VDB[("Vector store<br/>SQLite, then pgvector<br/>Phase 2")]
        SEARCH["Semantic search, Phase 2<br/>(hybrid and reranking<br/>planned for Phase 3)"]
    end

    subgraph ANALYTICS["Analytics: structured data"]
        SQLTOOL["Safe Text-to-SQL<br/>Phase 4"]
        PG[("PostgreSQL<br/>read-only access<br/>Phase 4")]
    end

    MCP["MCP tools<br/>Phase 5"]

    subgraph QUALITY["Quality and operations"]
        EVAL["Evaluations and RAGAS<br/>Phase 6"]
        OBS["MLflow: experiments, traces<br/>Phases 6 and 7"]
        OPS["LLMOps: Docker,<br/>GitHub Actions, deployment<br/>Phase 8"]
    end

    U ==>|"works today"| LLM
    U ==>|"works today"| SEARCH
    U -.-> API
    API -.-> GIN
    GIN -.-> AGENT
    AGENT <-.-> MEM
    AGENT <-.->|"prompt, decision"| LLM
    AGENT -.->|"document question"| SEARCH
    AGENT -.->|"data question"| SQLTOOL
    AGENT -.->|"other tools"| MCP
    AGENT -.->|"draft answer"| GOUT
    GOUT -.->|"answer and sources"| U

    DOCS -.-> CHUNK
    CHUNK -.-> EMB
    EMB ==> VDB
    SEARCH ==> VDB
    SQLTOOL -.-> PG

    SERVICE -.->|"traces"| OBS
    EVAL -.->|"scores"| OBS
    OPS -.->|"tests, ships"| SERVICE

    classDef built fill:#d5f0dc,stroke:#2e7d4f,stroke-width:3px,color:#12351f
    classDef planned fill:#f2f2f2,stroke:#8a8a8a,stroke-dasharray:5 4,color:#333333
    class U,LLM,EMB,VDB,SEARCH built
    class API,GIN,AGENT,MEM,GOUT,DOCS,CHUNK,SQLTOOL,PG,MCP,EVAL,OBS,OPS planned
```

**Reading it.** There are two routes to an answer. The **knowledge** route finds relevant
passages. The **analytics** route runs a checked query. The agent chooses between them, the model
writes the answer, and guardrails check what goes in and out. The quality box watches all of it.

## How the application evolves

Each phase leaves a working application that can do one more thing.

| Phase | Study guide | Concepts | What the application can do afterwards | Status |
|---|---|---|---|---|
| 0 Engineering foundations | [`PHASE_00`](lessons/PHASE_00_ENGINEERING_FOUNDATIONS.md) | Git, uv, pytest | Install and test itself reliably | **Built** |
| 1 LLM fundamentals | [`PHASE_01`](lessons/PHASE_01_LLM_FUNDAMENTALS.md) | LLM API, 1 Tokens, 2 Context windows | Answer from the model's general knowledge, and know the size and cost of each call | **Built** |
| 2 Semantic search | [`PHASE_02`](lessons/PHASE_02_SEMANTIC_SEARCH.md) | 3 Embeddings, 4 Vector databases, 5 Semantic search | Find text by meaning | **Built** |
| 3 RAG | `PHASE_03_RAG.md` | 6 Chunking, 7 RAG, 8 Hybrid search, 9 Reranking | Answer from your documents, with sources, over HTTP | Planned |
| 4 Database tools | `PHASE_04_DATABASE_TOOLS.md` | 11 Structured outputs, 12 Function calling | Answer number questions with safe SQL | Planned |
| 5 AI agents | `PHASE_05_AI_AGENTS.md` | 10 Loop engineering, 13 AI agents, 14 Agentic workflows, 15 LangGraph, 16 LangChain, 17 MCP, 18 Agent memory | Choose its own steps, combine sources and remember the conversation | Planned |
| 6 Evaluation | `PHASE_06_EVALUATION.md` | 19 LLM evaluations, 20 RAGAS | Prove how good its answers are | Planned |
| 7 Reliability | `PHASE_07_RELIABILITY.md` | 21 Guardrails, 22 LLM observability | Refuse unsafe requests, and explain its own failures | Planned |
| 8 Deployment | `PHASE_08_DEPLOYMENT.md` | 23 LLMOps | Run outside your laptop and be updated safely | Planned |

Future study guides are created when we reach their phase.

**Two notes on order.** Loop engineering is number 10 in the curriculum, but we teach it in Phase
5, after function calling, because a loop needs something to repeat. Evaluation has its own phase,
but every earlier phase already includes a small set of test questions, so Phase 6 starts from real
examples.

## How we learn each concept

**What → Why → How → Connect → Implement → Test → Review**

| Step | The question it answers | What it produces |
|---|---|---|
| **What** | What is this, in plain words? | A short definition and an example |
| **Why** | What goes wrong without it? | The problem it solves |
| **How** | What happens step by step? | A diagram and a short summary. Code is explained by comments in the code files, not copied into the guide |
| **Connect** | Where does it fit in our application? | Links to the concepts before and after |
| **Implement** | Can we build the smallest useful version? | Working code in `src/` |
| **Test** | How do we know it works? | Automated tests, and a real run |
| **Review** | Do *you* understand it? | Knowledge check answered, result in `PROGRESS.md` |

Three working rules:

- **Small steps.** One concept at a time. The next one waits until you approve the last.
- **Simple version first.** We build the basic form by hand before using a library for it, so you
  know what the library does for you.
- **Free tests by default.** Automated tests use fakes. You run paid calls yourself, on purpose.

## Who does what

| | ChatGPT: planner and tutor | Claude Code: builder | You: owner and engineer |
|---|---|---|---|
| **Plans** | Curriculum, scope and lesson goals | Points out conflicts and risks | Approves scope and order |
| **Builds** | Drafts the task instructions | Writes code, tests and docs in the repository | Does the exercises, and writes some of the code |
| **Checks** | Asks questions and explains again | Runs tests and reports real results | Runs the application, reads the code, questions both assistants |
| **Decides** | No | No | **Yes**: commits, pushes, spending, and moving on |
| **Does not** | See the repository unless you share it | Commit, push or make paid calls without approval | Paste API keys into either assistant |

An assistant saying "it works" is a claim. A test result or a run you saw yourself is evidence.

## The 23 concepts

Concepts 1 to 5 are **built**. The rest are **planned**. Technology choices are our current intention, and may
change when we reach the phase. "Verify" has two halves: your **understanding**, and the
**implementation**.

### 1. Tokens

*Phase 1 · Built, knowledge check pending*

- **What it is.** The pieces of text a model reads and writes: a word, part of a word, or
  punctuation. Each piece has a number. A long or unusual word can be several tokens.
- **Why it matters.** Models charge by the token and have limits counted in tokens, not words.
- **How we implemented it.** Show the token count of each `ask()` call from the usage data in
  the API response, and estimate the count *before* sending.
- **Technologies.** OpenAI response usage data, and `tiktoken` (OpenAI's tokenizer library).
- **Connects to.** *Builds on* the LLM API call. *Leads to* context windows (2) and chunking (6),
  which are both budgets measured in tokens.
- **Skills you will develop.** Estimating the size and cost of a prompt, and spotting waste.
- **How we verify.** *Understanding:* explain why a short sentence can have more tokens than words.
  *Implementation:* tests check the counting and cost arithmetic, and you compare one estimate with
  the count the API reports.

### 2. Context windows

*Phase 1 · Built, knowledge check pending*

- **What it is.** The most tokens a model can handle in one call. Instructions, question, supplied
  text and the answer all share it.
- **Why it matters.** Text that does not fit is rejected or lost. Even text that does fit costs
  money, and too much of it can bury the important part.
- **How we implemented it.** Add a check that measures a prompt against a token budget, keeps
  room for the answer, and gives a clear error when it will not fit.
- **Technologies.** `tiktoken`, and the API's output limit and "incomplete answer" status.
- **Connects to.** *Builds on* tokens (1). *Leads to* chunking (6), RAG (7) and agent memory (18),
  which all exist because we cannot send everything.
- **Skills you will develop.** Budgeting a prompt, and deciding what to leave out.
- **How we verify.** *Understanding:* explain why a huge window does not remove the need for search.
  *Implementation:* tests cover a prompt below, at and above the budget.

### 3. Embeddings

*Phase 2 · Built, knowledge check pending*

- **What it is.** A list of numbers that represents the meaning of a text. Texts with similar
  meanings get similar lists.
- **Why it matters.** "Cannot log in" and "password problem" share no words. Embeddings let a
  program see that they are related.
- **How we implemented it.** Add an `embed()` function beside `ask()`, embed a small set of
  texts, and store each vector with its text. Indexing always replaces every row, so vectors from two
  models never mix.
- **Technologies.** OpenAI `text-embedding-3-small`, plain Python and SQLite. Ollama models later.
- **Connects to.** *Builds on* tokens (1), since embedding models also have input limits. *Leads to*
  vector databases (4) and semantic search (5).
- **Skills you will develop.** Turning text into comparable data, and knowing when to re-embed.
- **How we verify.** *Understanding:* explain why vectors from two different models cannot be
  compared. *Implementation:* tests with fixed, fake vectors, and one real run where related
  sentences score higher than unrelated ones.

### 4. Vector databases

*Phase 2 · Built, knowledge check pending*

- **What it is.** Storage that can find the vectors closest to a given vector, quickly.
- **Why it matters.** Comparing a question with every stored vector is fine for hundreds of rows
  and slow for millions. An index avoids checking them all.
- **How we implemented it.** Start with vectors in SQLite and compare against every row. Then
  move the same data to PostgreSQL with pgvector and measure both.
- **Technologies.** SQLite first, then PostgreSQL with pgvector.
- **Connects to.** *Builds on* embeddings (3). *Leads to* semantic search (5) and hybrid search (8),
  where PostgreSQL also provides keyword search.
- **Skills you will develop.** Designing a table for vectors, and judging when an index is worth it.
- **How we verify.** *Understanding:* explain what an approximate index gives up in exchange for
  speed. *Implementation:* both stores pass the same tests and return the same top results on our
  data, with timings recorded.

### 5. Semantic search

*Phase 2 · Built, knowledge check pending*

- **What it is.** Finding text by meaning: embed the question, compare it with the stored vectors,
  and return the closest matches.
- **Why it matters.** It decides what the model gets to see. If the right passage is not found, no
  prompt can fix the answer.
- **How we implemented it.** Write cosine similarity by hand, return the top results with
  their scores, and add a minimum score so unrelated questions can return nothing.
- **Technologies.** Plain Python, then pgvector's distance operators.
- **Connects to.** *Builds on* embeddings (3) and vector databases (4). *Leads to* RAG (7), hybrid
  search (8) and reranking (9).
- **Skills you will develop.** Building and judging a search, and choosing a cut-off from evidence.
- **How we verify.** *Understanding:* explain why a score of 0.40 does not mean "40% correct".
  *Implementation:* tests on small vectors worked out by hand, plus a set of questions with known
  right answers.

### 6. Chunking

*Phase 3 · Planned*

- **What it is.** Splitting long documents into smaller passages before embedding them.
- **Why it matters.** One vector for a 50-page document is too vague to match a specific question. A
  passage that is too small loses its meaning.
- **How we plan to implement it.** Split by headings and paragraphs with a token limit and a small
  overlap, and keep the source and position of every chunk so answers can cite it.
- **Technologies.** Plain Python and `tiktoken`, before any library splitter.
- **Connects to.** *Builds on* tokens (1), context windows (2) and embeddings (3). *Leads to* RAG (7).
- **Skills you will develop.** Preparing real documents, and testing chunk sizes instead of guessing.
- **How we verify.** *Understanding:* describe one failure caused by chunks that are too big and one
  by chunks that are too small. *Implementation:* tests prove that no text is lost, limits hold and
  every chunk knows its source.

### 7. RAG

*Phase 3 · Planned*

- **What it is.** Retrieval-augmented generation: find relevant passages, put them in the prompt,
  and ask the model to answer from them.
- **Why it matters.** The model has never seen your documents. RAG supplies them at question time,
  without retraining, and makes answers checkable.
- **How we plan to implement it.** Build a `retrieve → build prompt → generate` pipeline, return the
  answer with its sources, say so when nothing relevant is found, and serve it over HTTP.
- **Technologies.** Our own search and `ask()`, plus FastAPI.
- **Connects to.** *Builds on* everything from 1 to 6. *Leads to* hybrid search (8) and reranking
  (9), which improve it, and to evaluations (19) and RAGAS (20), which measure it.
- **Skills you will develop.** Building a full AI pipeline, and telling a retrieval failure from a
  generation failure.
- **How we verify.** *Understanding:* given a wrong answer, find which step failed.
  *Implementation:* pipeline tests with a fake model, API tests, and a question the documents cannot
  answer.

### 8. Hybrid search

*Phase 3 · Planned*

- **What it is.** Combining keyword search with semantic search.
- **Why it matters.** Meaning-based search can miss exact terms such as a product code or a name.
  Keyword search misses rephrasings. Together they cover each other.
- **How we plan to implement it.** Run both searches and merge the two rankings with reciprocal rank
  fusion, a simple formula that rewards results ranked high in either list. Add filters such as date
  or document type.
- **Technologies.** PostgreSQL full-text search and pgvector.
- **Connects to.** *Builds on* semantic search (5) and vector databases (4). *Leads to* reranking (9).
- **Skills you will develop.** Combining ranked lists, and using SQL and vectors together.
- **How we verify.** *Understanding:* give one question that each search type fails alone.
  *Implementation:* those questions become tests, and we compare all three methods on one question set.

### 9. Reranking

*Phase 3 · Planned*

- **What it is.** A second, more careful pass that reorders the first search results.
- **Why it matters.** The first search is fast and rough. A reranker reads the question and each
  passage together, so the best passage reaches the top.
- **How we plan to implement it.** Fetch about 20 candidates, rerank them, keep the best few, and
  keep the step only if it improves our measurements enough to justify the delay.
- **Technologies.** A cross-encoder (a small model that scores a question and passage together) or
  an LLM. We choose when we get there.
- **Connects to.** *Builds on* semantic (5) and hybrid search (8). *Leads to* better input for RAG
  (7), measured by evaluations (19).
- **Skills you will develop.** Trading speed against quality, using numbers.
- **How we verify.** *Understanding:* explain why we do not rerank every document.
  *Implementation:* a before-and-after comparison of ranking quality and response time.

### 10. Loop engineering

*Phase 5 · Planned*

- **What it is.** Designing the repeating cycle an AI system runs in: act, look at the result, check
  it, then continue or stop. The term is new, and people use it slightly differently.
- **Why it matters.** One call often is not enough. But a loop with no good check repeats mistakes,
  and one with no limit wastes money.
- **How we plan to implement it.** Write a small loop by hand with a clear goal, a check after each
  step, useful error feedback to the model, and limits on steps, time and cost.
- **Technologies.** Plain Python, with our own `llm` module.
- **Connects to.** *Builds on* function calling (12), which is a single turn of the loop. *Leads to*
  AI agents (13), workflows (14) and LangGraph (15).
- **Skills you will develop.** Writing stopping rules, and designing checks code can perform.
- **How we verify.** *Understanding:* name three ways a loop should be able to stop.
  *Implementation:* tests with a fake model prove that it stops on success, at the limit and after
  repeated errors.

### 11. Structured outputs

*Phase 4 · Planned*

- **What it is.** Making the model answer in a fixed shape, such as named fields with set types,
  instead of free text.
- **Why it matters.** Code cannot rely on a paragraph. It can rely on `{"category": "refund"}`.
- **How we plan to implement it.** Describe the shape as a Pydantic class, request it from the API,
  and handle refusals and cut-off answers. We also check the values, because the right shape can
  still hold a wrong answer.
- **Technologies.** Pydantic and OpenAI structured outputs.
- **Connects to.** *Builds on* the LLM API call. *Leads to* function calling (12), which uses the
  same idea to describe a tool's inputs.
- **Skills you will develop.** Designing schemas, and validating model output.
- **How we verify.** *Understanding:* explain the difference between a *valid* and a *correct*
  answer. *Implementation:* tests for a good reply, a refusal and an incomplete reply.

### 12. Function calling

*Phase 4 · Planned*

- **What it is.** The model asks for one of our functions by name, with arguments. Our code decides
  whether to run it, then sends the result back.
- **Why it matters.** It connects the model to live data and actions, while control stays in code.
- **How we plan to implement it.** Start with one harmless read-only tool. Then add a safe
  Text-to-SQL tool that runs checked, read-only queries.
- **Technologies.** OpenAI function calling, Pydantic and PostgreSQL.
- **Connects to.** *Builds on* structured outputs (11). *Leads to* loop engineering (10), AI agents
  (13) and MCP (17).
- **Skills you will develop.** Writing clear tool descriptions, and never trusting model-made
  arguments.
- **How we verify.** *Understanding:* explain who actually runs the function. *Implementation:* tests
  for valid calls, unknown tools and bad arguments, and a list of dangerous queries that must all be
  blocked.

### 13. AI agents

*Phase 5 · Planned*

- **What it is.** A model that works toward a goal by choosing its own next step, using tools in a
  loop until it is done.
- **Why it matters.** Some questions need several steps that we cannot list in advance, such as a
  database query followed by a policy search.
- **How we plan to implement it.** Give our loop two tools, document search and safe SQL. Later,
  rebuild it with a framework and compare.
- **Technologies.** Our own loop first, then LangChain and LangGraph.
- **Connects to.** *Builds on* function calling (12) and loop engineering (10). *Leads to* workflows
  (14), memory (18) and guardrails (21).
- **Skills you will develop.** Building an agent, and knowing when *not* to use one.
- **How we verify.** *Understanding:* choose between a fixed pipeline and an agent for three
  example tasks. *Implementation:* tests check that it picks the right tool and respects its limits.

### 14. Agentic workflows

*Phase 5 · Planned*

- **What it is.** A process whose main path is set by code, with a model making decisions at certain
  points. It sits between a fixed pipeline and a free agent.
- **Why it matters.** It is easier to predict, test and debug than a free agent. Most tasks do not
  need full freedom.
- **How we plan to implement it.** Classify each question as document, data, both or out of scope,
  and send it down the matching path.
- **Technologies.** Plain Python and structured outputs, then LangGraph.
- **Connects to.** *Builds on* structured outputs (11) and AI agents (13). *Leads to* LangGraph (15).
- **Skills you will develop.** Splitting a problem into steps, and giving the model only the
  decisions that need it.
- **How we verify.** *Understanding:* draw the route for each type of question. *Implementation:*
  routing tests on labelled questions, including out-of-scope ones.

### 15. LangGraph

*Phase 5 · Planned*

- **What it is.** A library for building AI workflows as a graph: steps are nodes, arrows decide what
  runs next, and shared state travels between them.
- **Why it matters.** Branches, retries, pauses for human approval and resuming after a crash become
  hard to manage in plain code.
- **How we plan to implement it.** Rebuild our hand-written workflow as a graph with saved state and
  one human-approval step.
- **Technologies.** LangGraph.
- **Connects to.** *Builds on* loops (10), agents (13) and workflows (14). *Leads to* agent memory
  (18), which can use its saved state. LangChain (16) agents run on it.
- **Skills you will develop.** Modelling a process as states and transitions.
- **How we verify.** *Understanding:* say what the graph gives us that our own loop did not.
  *Implementation:* the graph passes the same tests as the hand-written version, and resumes after
  being stopped.

### 16. LangChain

*Phase 5 · Planned*

- **What it is.** A library of ready-made parts for AI applications: one interface to many models,
  tools, document loaders and a standard agent.
- **Why it matters.** It saves time and is widely used. It also hides details, so we use it after
  building those parts ourselves.
- **How we plan to implement it.** Recreate our agent with LangChain's ready-made agent, compare it
  with our version, and keep only what earns its place.
- **Technologies.** LangChain and its OpenAI integration.
- **Connects to.** *Builds on* function calling (12) and agents (13). *Pairs with* LangGraph (15):
  LangChain offers the quick start, LangGraph the detailed control. *Leads to* MCP (17), whose tools
  it can use.
- **Skills you will develop.** Judging a framework: what it saves, hides and costs.
- **How we verify.** *Understanding:* point to the part of our own code that each LangChain piece
  replaces. *Implementation:* both agents run on the same questions and are compared.

### 17. MCP

*Phase 5 · Planned*

- **What it is.** The Model Context Protocol: a shared standard for offering tools and data to AI
  applications.
- **Why it matters.** Without it, every application needs its own connector for every tool. With it,
  one tool server works with many applications.
- **How we plan to implement it.** Offer our document search and safe SQL as an MCP server,
  restricted to this machine, then use them from our agent and from another MCP client.
- **Technologies.** FastMCP or the official MCP Python library.
- **Connects to.** *Builds on* function calling (12) and agents (13). *Leads to* guardrails (21),
  because every connected tool is also a new risk.
- **Skills you will develop.** Building reusable tools, and thinking about who may call them.
- **How we verify.** *Understanding:* explain the difference between function calling and MCP.
  *Implementation:* tests list and call each tool, and the safety rules hold when called through MCP.

### 18. Agent memory

*Phase 5 · Planned*

- **What it is.** Information kept between steps or conversations. *Short-term* memory is the
  current conversation. *Long-term* memory is what is saved for later.
- **Why it matters.** Model calls remember nothing. Without memory, "and last month?" makes no sense.
- **How we plan to implement it.** Save recent messages first, then summarize older ones to fit a
  token budget. Long-term facts come last, with a way to view and delete them.
- **Technologies.** LangGraph saved state and PostgreSQL.
- **Connects to.** *Builds on* context windows (2) and LangGraph (15). *Leads to* guardrails (21),
  since stored information raises privacy questions.
- **Skills you will develop.** Deciding what to remember, what to forget and for how long.
- **How we verify.** *Understanding:* explain why "save everything" is a poor plan.
  *Implementation:* tests for follow-up questions, budget limits, deletion, and no leaks between
  conversations.

### 19. LLM evaluations

*Phase 6 · Planned*

- **What it is.** Repeatable tests that score the quality of AI answers against a set of questions
  with known expectations.
- **Why it matters.** Answers vary, and wrong ones sound convincing. Trying a few by hand proves
  little.
- **How we plan to implement it.** Collect real questions from every phase, score retrieval and
  answers separately, use code checks first, then a model as judge that we compare with your own
  grading.
- **Technologies.** pytest, our own scoring code, and MLflow to record each run.
- **Connects to.** *Builds on* RAG (7) and agents (13). *Leads to* RAGAS (20), observability (22) and
  LLMOps (23), where a drop in score can block a release.
- **Skills you will develop.** Writing a fair test set, and reading scores honestly.
- **How we verify.** *Understanding:* explain why 5 out of 5 is weak evidence. *Implementation:* we
  break the application on purpose, and the score must drop.

### 20. RAGAS

*Phase 6 · Planned*

- **What it is.** A library of ready-made measurements for RAG, such as whether an answer is
  supported by its sources and whether the right passages were found.
- **Why it matters.** It gives standard measures for things that are hard to check with simple code.
- **How we plan to implement it.** Run a few RAGAS metrics on our test set, and compare them with our
  own scores and your manual grading before trusting them.
- **Technologies.** RAGAS and MLflow. Many of its metrics use a model as judge, so runs cost money.
- **Connects to.** *Builds on* evaluations (19) and RAG (7). *Leads to* LLMOps (23), as a regular
  quality check.
- **Skills you will develop.** Choosing metrics, and questioning automatic scores.
- **How we verify.** *Understanding:* explain what a high "faithfulness" score does *not* tell you.
  *Implementation:* a report for one test set, with disagreements between RAGAS and you examined.

### 21. Guardrails

*Phase 7 · Planned*

- **What it is.** Checks around the model that block or limit unsafe input, output and actions.
- **Why it matters.** Documents can contain hidden instructions, users can ask for things they should
  not see, and models make mistakes. A polite request in the prompt is not a security control.
- **How we plan to implement it.** Layer the checks: input limits, retrieved text treated as data and
  not as instructions, tool permissions, read-only SQL, output checks, and approval for risky
  actions.
- **Technologies.** Plain Python, Pydantic and PostgreSQL permissions first. A guardrails library
  only if we find a gap.
- **Connects to.** *Builds on* function calling (12), agents (13), MCP (17) and memory (18). *Leads
  to* observability (22), which shows what was blocked, and LLMOps (23).
- **Skills you will develop.** Thinking like an attacker, and enforcing rules in code.
- **How we verify.** *Understanding:* explain prompt injection, and why a prompt alone cannot stop
  it. *Implementation:* a set of attack examples runs with the tests, and we also count harmless
  questions blocked by mistake.

### 22. LLM observability

*Phase 7 · Planned*

- **What it is.** Recording what happened inside each request: the steps, prompts, passages found,
  tool calls, tokens, cost, time and errors.
- **Why it matters.** When an answer is wrong, you need to see which step caused it. An ordinary log
  line saying "200 OK" does not tell you.
- **How we plan to implement it.** Trace each step of a request, record cost and time, keep secrets
  and private text out, and turn real failures into new evaluation questions.
- **Technologies.** MLflow tracing.
- **Connects to.** *Builds on* evaluations (19) and the full pipeline. *Leads to* LLMOps (23), which
  acts on what we see.
- **Skills you will develop.** Debugging from evidence, and finding slow or expensive steps.
- **How we verify.** *Understanding:* find the cause of a failure using only its trace.
  *Implementation:* tests check that the steps are recorded and that no key appears in a trace.

### 23. LLMOps

*Phase 8 · Planned*

- **What it is.** The habits and tools for running an AI application over time: releasing, watching,
  controlling cost and improving it safely.
- **Why it matters.** Prompts, models and data all change behaviour, even when the code does not.
- **How we plan to implement it.** Version prompts and model settings, run tests and a small
  evaluation on every change, package the application, deploy it, and practise rolling back.
- **Technologies.** Docker, GitHub Actions, MLflow and a hosting service we have not chosen yet.
- **Connects to.** *Builds on* everything, especially evaluations (19), guardrails (21) and
  observability (22). *Leads to* the next improvement: what we learn in use feeds the next version.
- **Skills you will develop.** Releasing with confidence, and recovering when a release goes wrong.
- **How we verify.** *Understanding:* describe how you would safely change to a new model.
  *Implementation:* a deliberately bad change is stopped by the checks, and a rollback works.

## Engineering topics around the AI

These are not among the 23 concepts, but the application needs them.

| Topic | What it is | Why we need it | Phase | Status |
|---|---|---|---|---|
| **Git** | Version history for files | Undo mistakes, and see what changed and why | 0 | **In use** |
| **Pytest** | Runs automated tests | Catch broken code in seconds, for free | 0 | **In use** |
| **PostgreSQL** | A full database server | Holds vectors, keyword search and analytics data in one place | 2, then 4 | **In use** (optional) for search |
| **FastAPI** | Python library for web APIs | Lets other programs use the assistant | 3 | Planned |
| **Safe Text-to-SQL** | Turns a question into a checked, read-only query | Exact answers to "how many" questions, which RAG does badly | 4 | Planned |
| **MLflow** | Records experiments and traces | Compare versions, and see inside a request | 6, then 7 | Planned |
| **Docker** | Packages an application with everything it needs | Runs the same on your laptop and on a server | 8 | Planned |
| **GitHub Actions** | Runs jobs when code is pushed | Tests every change automatically | 8 | Planned |
| **Deployment** | Running the application on a server | Usable without your laptop | 8 | Planned |

**What "safe" means in Text-to-SQL.** The model only proposes a query. Code and the database then
enforce the limits:

1. A database account that can only read, and only the tables we allow.
2. One `SELECT` statement per request. Anything else is refused.
3. A row limit and a time limit.
4. The query is shown with the answer, so you can check it.

## Connections to your other projects

These projects stay separate. We reuse *ideas and lessons*. No code is imported from them, and
nothing is connected to them.

| Project | What it is | What it teaches this project | Where it helps |
|---|---|---|---|
| **rag-from-scratch** | Your first RAG application, with labs on tokens, evaluation, orchestration, agents, MCP and MLflow | The direct ancestor. Its known gaps set our plan: no automated tests, no minimum score, no chunking, and counting questions fail | Phases 1 to 7 |
| **Private assistant project** | A local-first assistant for tasks, notes, reminders and a calendar, using a local model | "The model proposes; code checks, saves and reports", confirmation before risky changes, and answers from notes with links to their source | Phases 3, 4, 5 and 7, and Ollama later |
| **AI Sentinel** | A reliability engine that detects, diagnoses and helps fix failures in an AI service | Tracing each stage, comparing with a baseline, checking that a fix worked, and an evaluation whose score fell from 5/5 to 68% once it ran enough trials | Phases 6, 7 and 8 |
| **Private forecasting project** | A forecasting benchmark on time-series data | Fair evaluation: rules fixed in advance, separate validation and test data, and limitations written down. It is also an example of the structured data the analytics side is for | Phases 4 and 6 |

**The thread between them:** the forecasting project measures predictions, AI Sentinel watches
running systems, the private assistant keeps a model under control, and rag-from-scratch answers
from data. This project
brings those four habits together in one application.

## Open decisions

| Decision | Needed by | Current thinking |
|---|---|---|
| Which real documents and dataset to use | Phase 3 | Phase 2 uses 15 invented shop policies. Real ones must be safe to send to OpenAI |
| When to add Ollama as a second model provider | After the OpenAI version works | Agreed for later, with no phase fixed |
| Which reranker to use | Phase 3 | Decide from measurements |
| Where to deploy | Phase 8 | Not chosen |

**Already decided:** OpenAI first, SQLite with a full comparison before pgvector, and
`rag-from-scratch` stays a separate project.
