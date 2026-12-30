"""Time both stores on made-up vectors. Free: no API calls.

    uv run python benchmarks/compare_stores.py

It overwrites the passages in the test database, never your real one.
"""

import random
import time

from knowledge_assistant.embeddings import DIMENSIONS
from knowledge_assistant.store import PostgresStore, SQLiteStore

ROWS = 5_000
QUERIES = 10
random.seed(1)  # the same "random" numbers on every run

# Real texts form topics, so we make 100 topic centres and scatter rows around them.
topics = [[random.gauss(0, 1) for _ in range(DIMENSIONS)] for _ in range(100)]


def near_a_topic() -> list[float]:
    return [number + random.gauss(0, 1) for number in random.choice(topics)]


rows = [(f"row {i}", near_a_topic()) for i in range(ROWS)]
queries = [near_a_topic() for _ in range(QUERIES)]


def run(name: str, store) -> list[set[str]]:
    """Print the average time per search, and return the top 10 rows for each query."""
    start = time.perf_counter()
    results = [{text for text, _ in store.search(query, 10)} for query in queries]
    print(f"{name:32} {(time.perf_counter() - start) / QUERIES * 1000:8.1f} ms per search")
    return results


sqlite = SQLiteStore(":memory:")
sqlite.replace(rows)
exact = run("SQLite, every row", sqlite)

postgres = PostgresStore("postgresql://localhost/knowledge_assistant_test")
postgres.db.execute("DROP INDEX IF EXISTS passages_hnsw")
postgres.replace(rows)
print("  same results as SQLite:", run("PostgreSQL, every row", postgres) == exact)

# HNSW links each vector to its near neighbours, so a search can hop towards the
# answer instead of checking every row. It is approximate: it can miss some.
start = time.perf_counter()
postgres.db.execute(
    "CREATE INDEX passages_hnsw ON passages USING hnsw (embedding vector_cosine_ops)"
)
print(f"Building the HNSW index took {time.perf_counter() - start:.1f} s")
postgres.db.execute("ANALYZE passages")  # tells PostgreSQL how big the table is now
found = run("PostgreSQL, HNSW index", postgres)
kept = sum(len(a & b) for a, b in zip(exact, found)) / (10 * QUERIES)
print(f"  share of the true top 10 it found: {kept:.0%}")

# Clean up, so the tests start with an ordinary empty table.
postgres.db.execute("DROP TABLE passages")
