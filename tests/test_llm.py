"""Tests for knowledge_assistant.llm. They use a fake client: no network, no cost.

They prove that our code behaves correctly around the API call. They cannot prove
that the real API works, that the key is valid, or that answers are any good.
"""

import pytest
from openai import OpenAIError

from knowledge_assistant import llm


class FakeOpenAI:
    """Stands in for openai.OpenAI and records how it was called."""

    # Every request is saved here, so a test can check exactly what was sent.
    calls: list[dict] = []

    def __init__(self):
        # Our code calls client.responses.create(...). Pointing `responses` back at
        # this same object makes that reach the create() method below.
        self.responses = self

    def create(self, **kwargs):
        # **kwargs collects the named arguments (model, input) into a dictionary.
        FakeOpenAI.calls.append(kwargs)
        # Build a tiny object with one attribute, output_text: all that ask() reads.
        return type("FakeResponse", (), {"output_text": "Paris"})()


# A fixture is setup that pytest runs before each test that names it as an argument.
# monkeypatch makes temporary changes and undoes them when the test ends.
@pytest.fixture
def fake_client(monkeypatch):
    FakeOpenAI.calls = []  # start each test with no recorded requests
    monkeypatch.setattr(llm, "OpenAI", FakeOpenAI)  # swap the real client for the fake
    # Remove your own OPENAI_MODEL setting so it cannot change the results.
    monkeypatch.delenv("OPENAI_MODEL", raising=False)
    return FakeOpenAI


def test_returns_the_generated_text(fake_client):
    assert llm.ask("Capital of France?") == "Paris"


def test_sends_the_question_and_default_model(fake_client):
    llm.ask("Capital of France?")
    # Comparing the whole list also proves that exactly one request was made.
    assert fake_client.calls == [{"model": llm.DEFAULT_MODEL, "input": "Capital of France?"}]


def test_model_comes_from_the_environment(fake_client, monkeypatch):
    monkeypatch.setenv("OPENAI_MODEL", "env-model")
    llm.ask("hi")
    assert fake_client.calls[0]["model"] == "env-model"


def test_model_argument_wins_over_the_environment(fake_client, monkeypatch):
    # Both are set, so this checks the order of choice.
    monkeypatch.setenv("OPENAI_MODEL", "env-model")
    llm.ask("hi", model="arg-model")
    assert fake_client.calls[0]["model"] == "arg-model"


def test_blank_question_is_rejected_before_any_call(fake_client):
    # pytest.raises passes only if the code inside it raises this error.
    with pytest.raises(ValueError):
        llm.ask("   ")
    # Nothing was sent, so a blank question costs nothing.
    assert fake_client.calls == []


def test_missing_api_key_raises_without_a_network_call(monkeypatch):
    # No fake here: the real client refuses to start without a key, before it
    # sends anything.
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(OpenAIError):
        llm.ask("hi")
