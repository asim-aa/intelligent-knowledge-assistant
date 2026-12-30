"""Tests for knowledge_assistant.llm. They use a fake client: no network, no cost."""

import pytest
from openai import OpenAIError

from knowledge_assistant import llm


class FakeOpenAI:
    """Stands in for openai.OpenAI and records how it was called."""

    calls: list[dict] = []

    def __init__(self):
        self.responses = self

    def create(self, **kwargs):
        FakeOpenAI.calls.append(kwargs)
        return type("FakeResponse", (), {"output_text": "Paris"})()


@pytest.fixture
def fake_client(monkeypatch):
    FakeOpenAI.calls = []
    monkeypatch.setattr(llm, "OpenAI", FakeOpenAI)
    monkeypatch.delenv("OPENAI_MODEL", raising=False)
    return FakeOpenAI


def test_returns_the_generated_text(fake_client):
    assert llm.ask("Capital of France?") == "Paris"


def test_sends_the_question_and_default_model(fake_client):
    llm.ask("Capital of France?")
    assert fake_client.calls == [{"model": llm.DEFAULT_MODEL, "input": "Capital of France?"}]


def test_model_comes_from_the_environment(fake_client, monkeypatch):
    monkeypatch.setenv("OPENAI_MODEL", "env-model")
    llm.ask("hi")
    assert fake_client.calls[0]["model"] == "env-model"


def test_model_argument_wins_over_the_environment(fake_client, monkeypatch):
    monkeypatch.setenv("OPENAI_MODEL", "env-model")
    llm.ask("hi", model="arg-model")
    assert fake_client.calls[0]["model"] == "arg-model"


def test_blank_question_is_rejected_before_any_call(fake_client):
    with pytest.raises(ValueError):
        llm.ask("   ")
    assert fake_client.calls == []


def test_missing_api_key_raises_without_a_network_call(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(OpenAIError):
        llm.ask("hi")
