# Phase 2: Semantic Search

> **Status: built.** Not yet run with real embeddings. Knowledge check: **pending**.
> Guide to the whole journey: [MASTER_LEARNING_GUIDE.md](../MASTER_LEARNING_GUIDE.md).
> Previous: [Phase 1](PHASE_01_LLM_FUNDAMENTALS.md).

This phase finds text by **meaning** instead of by matching words.

| Concept | In one line | Code |
|---|---|---|
| 2.1 Embeddings (curriculum concept 3) | Turn text into numbers that capture meaning | [`embeddings.py`](../../src/knowledge_assistant/embeddings.py) |
| 2.2 Vector databases (concept 4) | Save those numbers and find the closest | [`store.py`](../../src/knowledge_assistant/store.py) |
| 2.3 Semantic search (concept 5) | Put the two together to answer a question | [`search.py`](../../src/knowledge_assistant/search.py) |

The comments in those files explain the code. This guide explains the ideas.

```mermaid
flowchart LR
    subgraph INDEX["Once: index"]
        P["15 passages"] --> E1["embed()"] --> S[("Store")]
    end
    subgraph ASK["Every question"]
        Q["Question"] --> E2["embed()"] --> C["Compare with<br/>every vector"]
        C --> M["Drop scores<br/>below 0.3"] --> R["Top 3 passages"]
    end
    S --> C
```

**The sample data** is [`data/passages.txt`](../../data/passages.txt): 15 short, invented policies
for an online shop, one per line. They are safe to send to OpenAI.

## 2.1 Embeddings

### What

An **embedding** is a list of numbers that represents the meaning of a text. Our model,
`text-embedding-3-small`, returns 1,536 numbers for any text, short or long. A list like this is
also called a **vector**. Texts with similar meanings get vectors that point in similar directions.

### Why

"My parcel turned up smashed" and "if something arrives broken" share no words. A keyword search
sees nothing in common. Embeddings place them close together.

### How

**Cosine similarity** measures how closely two vectors point the same way:

| Score | Meaning |
|---|---|
| 1 | Same direction |
| 0 | Unrelated |
| -1 | Opposite |

**Worked by hand** with tiny vectors, `[3, 4]` and `[4, 3]`:

1. Multiply in pairs and add: `3x4 + 4x3 = 24`
2. Length of each: `√(3² + 4²) = 5`
3. Divide: `24 / (5 x 5) = 0.96`, so they are very similar

The real calculation is the same, with 1,536 numbers instead of 2.

**Two rules**

- Use the same model for passages and questions. Each model has its own number space, so comparing
  across models gives nonsense. Changing the model means indexing everything again.
- A score is not a percentage. 0.40 does not mean "40% correct". It only ranks matches against each
  other.

## 2.2 Vector databases

### What

Storage that can find the vectors closest to a given one.

### Why

Every search must compare the question with the stored vectors. For 15 passages, any method is
instant. For a million, the method matters.

### How

We built the simple version first, then the real one. Both have the same two methods, `replace()` and
`search()`, so the search code does not care which it gets.

| | `SQLiteStore` | `PostgresStore` with pgvector |
|---|---|---|
| **Is** | One file, no setup | A database server |
| **Vector saved as** | JSON text | A real `vector(1536)` type |
| **Compared by** | Python, row by row | The database itself |
| **Good for** | Learning, small data | Growing data, many users |

**Measured on this laptop** with 5,000 made-up vectors:

| Method | Time per search | True top 10 found |
|---|---|---|
| SQLite, every row | 1,694 ms | 100% |
| PostgreSQL, every row | 27 ms | 100% |
| PostgreSQL with an HNSW index | 1.8 ms | 99% |

Most of the SQLite time goes on turning JSON back into numbers.

**HNSW** is an index that links each vector to its neighbours, so a search hops towards the answer
instead of checking every row. The trade is speed for certainty: it is **approximate**, and can miss
a true match. We do not use one in the application. Checking 15 rows is already instant and exact.

## 2.3 Semantic search

### What

Embed the question, find the closest stored passages, and return the best with their scores.

### Why

In Phase 3 the model will answer from whatever search finds. If the right passage is missing, no
prompt can fix the answer.

### How

- **Limit:** return at most 3 passages.
- **Minimum score:** drop anything below 0.3. Without this, a search *always* returns something, even
  for "Who will win the election?".

0.3 is a starting guess, not a measured value. The `check` command exists to replace it with evidence:
it asks 9 questions from [`data/questions.json`](../../data/questions.json), 7 with a known right
answer and 2 that the passages cannot answer.

## Run it

These are small paid calls. The passages are about 280 tokens, far below one cent.

```bash
uv run --env-file .env python -m knowledge_assistant.search index
uv run --env-file .env python -m knowledge_assistant.search "My parcel turned up smashed"
uv run --env-file .env python -m knowledge_assistant.search check
```

That uses SQLite. To use PostgreSQL, create the database once, add the line below to `.env`, and run
`index` again:

```bash
createdb knowledge_assistant
# in .env:  DATABASE_URL=postgresql://localhost/knowledge_assistant
```

## Test it

```bash
uv run pytest                                  # free
uv run python benchmarks/compare_stores.py     # free, about 30 seconds
```

The tests use tiny vectors that can be checked by hand, and run each search test against both stores.
The PostgreSQL ones need `createdb knowledge_assistant_test`, and are skipped without it. The tests
prove our code ranks correctly. They cannot prove that OpenAI's embeddings are good: `check` does that.

## Connect

- **Builds on Phase 1.** Embedding is another OpenAI call, also billed by the token, with a limit of
  8,192 tokens per text.
- **Leads to Phase 3.** RAG puts the passages found here into the prompt for `ask()`. Real documents
  are long, so chunking comes first. Hybrid search then adds keywords, for exact terms such as an
  order code.

## Exercises

1. Run `index`, then ask about a broken parcel without using any word from the passage.
2. Run `check`. Look at the lowest score of a right answer and the highest score of an unanswerable
   question. Is 0.3 between them? If not, change `MIN_SCORE`.
3. Add a passage and a matching test question to the data files. Run `index`, then `check`.
4. Switch to PostgreSQL and run `check` again. Do the scores change? Should they?
5. In `tests/test_search.py`, work out by hand why `mixed passage` scores 0.7071.

## Knowledge check

Status: **pending**. Results are recorded in [PROGRESS.md](../../PROGRESS.md).

1. Why can't you compare vectors from two different embedding models?
2. Why does a score of 0.40 not mean "40% correct"?
3. What does an approximate index such as HNSW give up in exchange for speed?
4. What would go wrong without a minimum score?
5. Why build the SQLite version if PostgreSQL is faster?

## Revision notes

- Embedding = text turned into a vector that captures meaning.
- Cosine similarity = how closely two vectors point the same way. Use it to rank.
- Same model for passages and questions, always.
- Brute force is exact but slows with size. HNSW is fast but approximate.
- A minimum score lets search say "nothing found". Choose it from evidence.
