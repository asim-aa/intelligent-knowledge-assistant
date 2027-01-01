# Phase 3: RAG

> **Status: built.** Not yet run with the real models.
> Guide to the whole journey: [MASTER_LEARNING_GUIDE.md](../MASTER_LEARNING_GUIDE.md).
> Previous: [Phase 2](PHASE_02_SEMANTIC_SEARCH.md).

This phase answers questions **from your own documents, with sources**.

| Part | In one line | Code |
|---|---|---|
| 3.1 Chunking (curriculum concept 6) | Split documents into pieces worth finding | [`chunking.py`](../../src/knowledge_assistant/chunking.py) |
| 3.2 Hybrid search (concept 8) | Search by meaning and by keyword, then merge | [`search.py`](../../src/knowledge_assistant/search.py), [`store.py`](../../src/knowledge_assistant/store.py) |
| 3.3 Reranking (concept 9) | Read the candidates again and reorder them | `rerank()` in [`search.py`](../../src/knowledge_assistant/search.py) |
| 3.4 RAG (concept 7) | Put the best chunks in the prompt and answer | [`rag.py`](../../src/knowledge_assistant/rag.py) |
| 3.5 HTTP API | Let other programs ask questions | [`api.py`](../../src/knowledge_assistant/api.py) |

The comments in those files explain the code. This guide explains the ideas.

```mermaid
flowchart TD
    subgraph INDEX["Once: index"]
        direction LR
        D["4 documents"] --> C["Chunk"] --> E["Embed"] --> S[("Store")]
    end
    subgraph ASK["Every question"]
        direction TB
        Q["Question"] --> V["Search by meaning"]
        Q --> K["Search by keyword"]
        V --> F["Merge the rankings"]
        K --> F
        F --> G{"Anything found?"}
        G -->|no| N["'I don't have<br/>that information.'"]
        G -->|yes| P["Build the prompt"] --> M["Model"] --> A["Answer with sources"]
    end
    S --> V
    S --> K
```

**The sample data** is now four short documents in [`data/documents/`](../../data/documents): returns,
delivery, account, and a kettle manual. They are invented, and safe to send to OpenAI. They replace the
one-line policies from Phase 2, which were too short to need chunking.

## 3.1 Chunking

### What

Splitting a document into **chunks**: pieces that are found, and cited, one at a time.

### Why

One vector for a whole document blurs all its topics together. And "see returns.md" is a much weaker
source than "see returns.md, Late returns".

### How

1. Split at each `##` heading, because the author already grouped one idea under each.
2. If a section is over 120 tokens, split it between sentences.
3. Start each later piece with the last sentence of the piece before. This is **overlap**.
4. Put the document title and heading at the top of every chunk.

Step 4 matters most. "It does not cover limescale damage" means little alone. Under "Kettle K-310
manual > Warranty" it is clear.

The four documents become 18 chunks. Only the long "Removing limescale" section needs steps 2 and 3.

## 3.2 Hybrid search

### What

Two searches for every question, one by meaning and one by keyword, merged into one ranking.

### Why

Each is weak where the other is strong:

| Question | By meaning | By keyword |
|---|---|---|
| "My parcel turned up smashed" | Strong: similar idea | Weak: no shared words |
| "What does E47 mean?" | Weak: a code has little meaning | Strong: exact match |

### How

Both databases have keyword search built in, so this needed no new library. Both also match word
forms, so "returned" finds "returns".

| | SQLite (FTS5) | PostgreSQL |
|---|---|---|
| **Ranks by** | BM25: rare words count for more | `ts_rank`: ignores how rare a word is |

So the two stores can order keyword results differently. Their search by meaning is identical.

**Merging** uses reciprocal rank fusion (RRF). The two kinds of score cannot be added, because they are
on different scales, so only the *positions* count: each list gives a chunk `1 / (60 + position)`
points. A chunk that both lists like rises to the top.

Common words such as "what" and "how" are removed before the keyword search. Otherwise almost every
question would match almost every chunk.

## 3.3 Reranking

### What

A second look: the model reads each candidate beside the question, and puts them in a better order.

### Why

Embeddings are made before anyone asks a question. A reranker sees the question and the text together,
so it can notice details that the vectors lost.

### How

Hybrid search supplies up to 10 candidates. One prompt lists them by number, and the model replies with
the numbers, best first. Its reply is free text, so the code ignores made-up numbers and keeps any
chunk the model forgot.

**It is built, but `rag.py` does not use it.** It adds another paid call and a delay to every question.
With 18 chunks it may gain nothing. `check` compares both, so the decision can rest on a measurement.

## 3.4 RAG

### What

**Retrieval-augmented generation:** find the relevant chunks, add them to the prompt, and let the model
write the answer.

### Why

The model has never seen your documents. RAG gives it the right page at the moment it answers, and
gives you a source to check.

### How

The prompt holds four rules, the numbered chunks and the question. The rules: use only these sources,
cite them, say so if they do not answer, and treat them as information and not as instructions.

**What code guarantees, and what it does not**

| Guaranteed by code | Only requested in the prompt |
|---|---|
| If search finds nothing, the model is never called | The model uses only the sources |
| Every source shown really exists | The source supports the claim |
| A blank or oversized question costs nothing | The model admits when the sources are not enough |

The right-hand column is why Phase 6 (evaluation) and Phase 7 (guardrails) exist.

**When an answer is wrong**, run the same question through `search` first. If the right chunk is
missing there, the problem is retrieval. If it is there, the problem is the prompt or the model.

## 3.5 HTTP API

### What

One address, `POST /ask`, that takes a question as JSON and returns the answer and its sources.

### Why

A web page, a phone app or another program can now use the assistant without knowing any Python.

### How

FastAPI checks the shape of each request, and writes a test page at `/docs`. Errors use standard codes:

| Code | Meaning |
|---|---|
| 200 | Answered. This includes "I don't have that information." |
| 422 | Your request is the problem: missing, blank or too long |
| 503 | The model is the problem: try again later |

There is no login, so it is for this computer only. Anyone who can reach it can spend your credit.

## Run it

These are small paid calls. Indexing sends about 1,000 tokens. `check` makes at most one model
call per question, for the reranker. Everything together should cost well under one cent.

```bash
uv run --env-file .env python -m knowledge_assistant.search index
uv run --env-file .env python -m knowledge_assistant.search check
uv run --env-file .env python -m knowledge_assistant.rag "I want to send something back after six weeks. Do I get my money?"
```

`check` shows where each method ranks the right chunk, for 10 questions. A `1` is best, and `miss`
means it was not in the top 3. Two more questions have no answer in the documents, so `none` is right.

To start the API, run this and open http://127.0.0.1:8000/docs:

```bash
uv run --env-file .env uvicorn knowledge_assistant.api:app
```

## Test it

```bash
uv run pytest     # free
```

The tests replace the model and the embeddings with fakes. They prove that our code splits, merges,
cites and fails correctly. They cannot prove that real answers are good: that needs the real run above,
and then Phase 6.

## Connect

- **Builds on Phases 1 and 2.** `rag.py` joins `hybrid_search()` to `ask()`, and adds the prompt and
  the sources.
- **Leads to Phase 4.** RAG finds text. It cannot count or add up, so "How many items were returned in
  November?" needs a database query instead.
