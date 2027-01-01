"""Fixtures shared by several test files. pytest loads this file by itself.

The PostgreSQL tests use a separate database, knowledge_assistant_test, so they can
never delete your real index. They are skipped if it cannot be reached.
"""

import psycopg
import pytest

from knowledge_assistant import embeddings, search
from knowledge_assistant.chunking import Chunk
from knowledge_assistant.store import PostgresStore, SQLiteStore

TEST_DATABASE = "postgresql://localhost/knowledge_assistant_test"


def vec(x, y):
    """A vector we can check by hand: two numbers, then zeros up to full size."""
    return [float(x), float(y)] + [0.0] * (embeddings.DIMENSIONS - 2)


PARCEL = Chunk("a.md: Parcels", "Parcels arrive in three days")
PASSWORD = Chunk("b.md: Password", "Reset a password by email")
MIXED = Chunk("c.md: Codes", "Error E47 means a broken sensor")

# Pretend meanings: x is "delivery", y is "account". Other questions mean "nothing here".
FAKE_VECTORS = {
    PARCEL.text: vec(1, 0),
    PASSWORD.text: vec(0, 1),
    MIXED.text: vec(1, 1),
    "where is my box?": vec(2, 0),
}


# Every test that uses `store` runs twice: once with each kind of store.
@pytest.fixture(params=["sqlite", "postgres"])
def store(request):
    if request.param == "sqlite":
        return SQLiteStore(":memory:")  # a temporary database, never saved to disk
    try:
        return PostgresStore(TEST_DATABASE)
    except psycopg.OperationalError:
        pytest.skip("PostgreSQL test database is not available")


@pytest.fixture
def indexed(store, monkeypatch):
    """A store that holds the three chunks above, with embeddings faked."""
    monkeypatch.setattr(
        search, "embed", lambda texts: [FAKE_VECTORS.get(text, vec(-1, -1)) for text in texts]
    )
    search.build_index([PARCEL, PASSWORD, MIXED], store)
    return store
