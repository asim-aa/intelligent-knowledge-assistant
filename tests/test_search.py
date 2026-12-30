"""Tests for embeddings, both stores and search. Free: embeddings are faked.

The PostgreSQL tests use a separate database, knowledge_assistant_test, so they can
never delete your real passages. They are skipped if it cannot be reached.
"""

import json
from pathlib import Path
from types import SimpleNamespace

import psycopg
import pytest

from knowledge_assistant import embeddings, search
from knowledge_assistant.store import PostgresStore, SQLiteStore

TEST_DATABASE = "postgresql://localhost/knowledge_assistant_test"


def vec(x, y):
    """A vector we can check by hand: two numbers, then zeros up to full size."""
    return [float(x), float(y)] + [0.0] * (embeddings.DIMENSIONS - 2)


# Pretend meanings: x is "delivery", y is "account".
FAKE_VECTORS = {
    "parcel passage": vec(1, 0),
    "password passage": vec(0, 1),
    "mixed passage": vec(1, 1),
    "where is my box?": vec(2, 0),
    "unrelated question": vec(-1, -1),
}
PASSAGES = ["parcel passage", "password passage", "mixed passage"]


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
def fake_embed(monkeypatch):
    monkeypatch.setattr(search, "embed", lambda texts: [FAKE_VECTORS[text] for text in texts])


def test_cosine_similarity_worked_out_by_hand():
    assert embeddings.cosine_similarity([1, 0], [5, 0]) == pytest.approx(1)  # same direction
    assert embeddings.cosine_similarity([1, 0], [0, 1]) == pytest.approx(0)  # right angle
    assert embeddings.cosine_similarity([1, 0], [-1, 0]) == pytest.approx(-1)  # opposite
    # (3*4 + 4*3) / (5 * 5) = 24 / 25
    assert embeddings.cosine_similarity([3, 4], [4, 3]) == pytest.approx(0.96)


def test_embed_sends_all_texts_in_one_request(monkeypatch):
    calls = []

    def create(**kwargs):
        calls.append(kwargs)
        return SimpleNamespace(data=[SimpleNamespace(embedding=[1.0]), SimpleNamespace(embedding=[2.0])])

    client = SimpleNamespace(embeddings=SimpleNamespace(create=create))
    monkeypatch.setattr(embeddings, "OpenAI", lambda: client)
    assert embeddings.embed(["a", "b"]) == [[1.0], [2.0]]
    assert calls == [{"model": embeddings.EMBEDDING_MODEL, "input": ["a", "b"]}]


def test_search_returns_best_match_first(store, fake_embed):
    search.build_index(PASSAGES, store)
    matches = search.search("where is my box?", store)
    # "password passage" scores 0, so the minimum score removes it.
    assert [text for text, _ in matches] == ["parcel passage", "mixed passage"]
    assert [score for _, score in matches] == pytest.approx([1, 0.7071], abs=0.001)


def test_search_respects_the_limit(store, fake_embed):
    search.build_index(PASSAGES, store)
    assert len(search.search("where is my box?", store, limit=1)) == 1


def test_unrelated_question_returns_nothing(store, fake_embed):
    search.build_index(PASSAGES, store)
    assert search.search("unrelated question", store) == []


def test_indexing_again_replaces_the_old_passages(store, fake_embed):
    search.build_index(PASSAGES, store)
    search.build_index(["parcel passage"], store)
    assert len(search.search("where is my box?", store, min_score=-1)) == 1


def test_every_expected_answer_matches_exactly_one_passage():
    # Guards the data files: a typo here would make `check` fail for no real reason.
    passages = Path("data/passages.txt").read_text().splitlines()
    for case in json.loads(Path("data/questions.json").read_text()):
        if case["expected"]:
            assert sum(p.startswith(case["expected"]) for p in passages) == 1
