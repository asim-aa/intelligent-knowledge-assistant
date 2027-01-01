"""Save chunks with their vectors, then find them by meaning or by keyword.

Two stores with the same methods, so the search code can use either:

- SQLiteStore: a single file. Python compares the question with every vector.
- PostgresStore: a database server. The pgvector extension compares inside it.
"""

import json
import sqlite3

import psycopg

from knowledge_assistant.chunking import Chunk
from knowledge_assistant.embeddings import DIMENSIONS, cosine_similarity

Row = tuple[Chunk, list[float]]  # a chunk and its vector
Match = tuple[Chunk, float]  # a chunk and its similarity score


class SQLiteStore:
    def __init__(self, path: str):
        self.db = sqlite3.connect(path)
        # FTS5 is SQLite's full-text search. It indexes the words of `text`, and the
        # UNINDEXED columns are only stored. "porter" reduces words to a stem, so
        # "returned" also matches "returns". Vectors are saved as JSON text.
        self.db.execute(
            "CREATE VIRTUAL TABLE IF NOT EXISTS chunks USING fts5("
            "source UNINDEXED, text, embedding UNINDEXED, tokenize = 'porter')"
        )

    def replace(self, rows: list[Row]) -> None:
        """Delete everything and save these rows instead."""
        # `with` makes this all or nothing: an error undoes the delete as well.
        with self.db:
            self.db.execute("DELETE FROM chunks")
            # The ? marks keep values separate from the SQL, so text in a document
            # can never run as a command (SQL injection).
            self.db.executemany(
                "INSERT INTO chunks VALUES (?, ?, ?)",
                [(chunk.source, chunk.text, json.dumps(vector)) for chunk, vector in rows],
            )

    def search(self, vector: list[float], limit: int) -> list[Match]:
        """Return the `limit` chunks closest in meaning, best first."""
        # Brute force: read and score every row. Simple and exact, but the work
        # grows with the number of rows.
        scored = [
            (Chunk(source, text), cosine_similarity(vector, json.loads(saved)))
            for source, text, saved in self.db.execute("SELECT * FROM chunks")
        ]
        return sorted(scored, key=lambda match: match[1], reverse=True)[:limit]

    def keyword_search(self, words: list[str], limit: int) -> list[Chunk]:
        """Return the `limit` chunks that best match any of the words, best first."""
        # Quotes make each word plain text, not part of the FTS5 query language.
        query = " OR ".join(f'"{word}"' for word in words)
        # FTS5 ranks with BM25: rare words count for more than common ones.
        found = self.db.execute(
            "SELECT source, text FROM chunks WHERE chunks MATCH ? ORDER BY rank LIMIT ?",
            (query, limit),
        )
        return [Chunk(source, text) for source, text in found]


class PostgresStore:
    def __init__(self, url: str):
        # autocommit saves each statement at once, except inside transaction().
        self.db = psycopg.connect(url, autocommit=True)
        self.db.execute("CREATE EXTENSION IF NOT EXISTS vector")
        # vector(1536) is pgvector's own type. It refuses vectors of another size.
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS chunks "
            f"(source TEXT, text TEXT, embedding vector({DIMENSIONS}))"
        )

    def replace(self, rows: list[Row]) -> None:
        """Delete everything and save these rows instead."""
        with self.db.transaction(), self.db.cursor() as cursor:
            cursor.execute("DELETE FROM chunks")
            # pgvector reads a vector written as text: "[0.1, 0.2, ...]".
            cursor.executemany(
                "INSERT INTO chunks VALUES (%s, %s, %s::vector)",
                [(chunk.source, chunk.text, str(vector)) for chunk, vector in rows],
            )

    def search(self, vector: list[float], limit: int) -> list[Match]:
        """Return the `limit` chunks closest in meaning, best first."""
        # <=> is pgvector's cosine distance: 0 is the same direction. Similarity is
        # 1 minus distance, which gives the same scores as SQLiteStore.
        found = self.db.execute(
            """
            SELECT source, text, 1 - (embedding <=> %(vector)s::vector)
            FROM chunks
            ORDER BY embedding <=> %(vector)s::vector
            LIMIT %(limit)s
            """,
            {"vector": str(vector), "limit": limit},
        )
        return [(Chunk(source, text), score) for source, text, score in found]

    def keyword_search(self, words: list[str], limit: int) -> list[Chunk]:
        """Return the `limit` chunks that best match any of the words, best first."""
        # A tsvector is a text's word stems, and a tsquery is what to look for. | means
        # "or". ts_rank is simpler than BM25: it ignores how rare a word is.
        found = self.db.execute(
            """
            SELECT source, text
            FROM chunks, to_tsquery('english', %(query)s) AS query
            WHERE to_tsvector('english', text) @@ query
            ORDER BY ts_rank(to_tsvector('english', text), query) DESC
            LIMIT %(limit)s
            """,
            {"query": " | ".join(words), "limit": limit},
        )
        return [Chunk(source, text) for source, text in found]


Store = SQLiteStore | PostgresStore
