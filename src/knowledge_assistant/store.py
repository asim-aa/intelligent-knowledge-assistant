"""Save passages with their vectors, and find the closest ones to a question.

Two stores with the same two methods, so the search code can use either:

- SQLiteStore: a single file. Python compares the question with every row.
- PostgresStore: a database server. The pgvector extension compares inside it.
"""

import json
import sqlite3

import psycopg

from knowledge_assistant.embeddings import DIMENSIONS, cosine_similarity

Row = tuple[str, list[float]]  # a passage and its vector
Match = tuple[str, float]  # a passage and its similarity score


class SQLiteStore:
    def __init__(self, path: str):
        self.db = sqlite3.connect(path)
        # SQLite has no vector type, so each vector is saved as JSON text.
        self.db.execute("CREATE TABLE IF NOT EXISTS passages (text TEXT, embedding TEXT)")

    def replace(self, rows: list[Row]) -> None:
        """Delete everything and save these rows instead."""
        # `with` makes this all or nothing: an error undoes the delete as well.
        with self.db:
            self.db.execute("DELETE FROM passages")
            # The ? marks keep values separate from the SQL, so text in a passage
            # can never run as a command (SQL injection).
            self.db.executemany(
                "INSERT INTO passages VALUES (?, ?)",
                [(text, json.dumps(vector)) for text, vector in rows],
            )

    def search(self, vector: list[float], limit: int) -> list[Match]:
        """Return the `limit` closest passages, best first."""
        # Brute force: read and score every row. Simple and exact, but the work
        # grows with the number of rows.
        scored = [
            (text, cosine_similarity(vector, json.loads(saved)))
            for text, saved in self.db.execute("SELECT text, embedding FROM passages")
        ]
        return sorted(scored, key=lambda match: match[1], reverse=True)[:limit]


class PostgresStore:
    def __init__(self, url: str):
        # autocommit saves each statement at once, except inside transaction().
        self.db = psycopg.connect(url, autocommit=True)
        self.db.execute("CREATE EXTENSION IF NOT EXISTS vector")
        # vector(1536) is pgvector's own type. It refuses vectors of another size.
        self.db.execute(
            f"CREATE TABLE IF NOT EXISTS passages (text TEXT, embedding vector({DIMENSIONS}))"
        )

    def replace(self, rows: list[Row]) -> None:
        """Delete everything and save these rows instead."""
        with self.db.transaction(), self.db.cursor() as cursor:
            cursor.execute("DELETE FROM passages")
            # pgvector reads a vector written as text: "[0.1, 0.2, ...]".
            cursor.executemany(
                "INSERT INTO passages VALUES (%s, %s::vector)",
                [(text, str(vector)) for text, vector in rows],
            )

    def search(self, vector: list[float], limit: int) -> list[Match]:
        """Return the `limit` closest passages, best first."""
        # <=> is pgvector's cosine distance: 0 is the same direction. Similarity is
        # 1 minus distance, which gives the same scores as SQLiteStore.
        return self.db.execute(
            """
            SELECT text, 1 - (embedding <=> %(vector)s::vector)
            FROM passages
            ORDER BY embedding <=> %(vector)s::vector
            LIMIT %(limit)s
            """,
            {"vector": str(vector), "limit": limit},
        ).fetchall()
