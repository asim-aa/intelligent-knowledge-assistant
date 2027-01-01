"""Tests for the RAG pipeline and the HTTP API. Free: the model and embeddings are faked."""

import pytest
from fastapi.testclient import TestClient
from openai import OpenAIError

from conftest import MIXED, PARCEL
from knowledge_assistant import api, rag, search
from knowledge_assistant.store import SQLiteStore

QUESTION = "where is my box?"  # finds PARCEL first, then MIXED


@pytest.fixture
def fake_model(monkeypatch):
    """Replaces the model. Set `reply` to choose its answer. `prompts` records its input."""

    class FakeModel:
        reply = "In three days [1]."
        prompts: list[str] = []

    def ask(prompt):
        FakeModel.prompts.append(prompt)
        if isinstance(FakeModel.reply, Exception):
            raise FakeModel.reply
        return FakeModel.reply

    FakeModel.prompts = []
    monkeypatch.setattr(rag, "ask", ask)
    return FakeModel


def test_prompt_contains_rules_numbered_sources_and_question(indexed, fake_model):
    rag.answer(QUESTION, indexed)
    [prompt] = fake_model.prompts
    assert prompt.startswith(rag.INSTRUCTIONS)
    assert f"[1] {PARCEL.text}\n\n[2] {MIXED.text}" in prompt
    assert prompt.endswith(f"Question: {QUESTION}")


def test_answer_returns_only_real_cited_sources(indexed, fake_model):
    fake_model.reply = "It may be broken [2], or lost [7]."  # there is no source 7
    assert rag.answer(QUESTION, indexed).sources == {2: MIXED}


def test_nothing_found_means_the_model_is_not_called(indexed, fake_model):
    result = rag.answer("Who will win the election?", indexed)
    assert result == rag.Answer(rag.NOT_FOUND, {})
    assert fake_model.prompts == []


def test_bad_questions_are_rejected_before_any_paid_call(indexed, monkeypatch):
    monkeypatch.setattr(search, "embed", lambda texts: pytest.fail("embedding was called"))
    for question in ["  ", "word " * 10_000]:
        with pytest.raises(ValueError):
            rag.answer(question, indexed)


@pytest.fixture
def client(tmp_path, indexed, fake_model, monkeypatch):
    """A test version of the API with its own small database file."""
    path = str(tmp_path / "test.db")  # a file, because each request opens it again
    search.build_index([PARCEL, MIXED], SQLiteStore(path))
    monkeypatch.setattr(api, "open_store", lambda: SQLiteStore(path))
    return TestClient(api.app)


def test_api_returns_the_answer_with_its_sources(client):
    response = client.post("/ask", json={"question": QUESTION})
    assert response.status_code == 200
    assert response.json() == {
        "answer": "In three days [1].",
        "sources": [{"number": 1, "source": PARCEL.source, "text": PARCEL.text}],
    }


@pytest.mark.parametrize("body", [{}, {"question": "  "}])
def test_api_rejects_a_missing_or_blank_question(client, body):
    assert client.post("/ask", json=body).status_code == 422


@pytest.mark.parametrize("error", [OpenAIError("secret details"), RuntimeError("cut off")])
def test_api_reports_a_model_failure_without_details(client, fake_model, error):
    fake_model.reply = error
    response = client.post("/ask", json={"question": QUESTION})
    assert response.status_code == 503
    assert "secret" not in response.text
