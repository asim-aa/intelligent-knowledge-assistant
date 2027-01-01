"""Tests for embeddings, both stores and every search method. Free: no real model is used."""

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from conftest import MIXED, PARCEL, PASSWORD
from knowledge_assistant import embeddings, search
from knowledge_assistant.chunking import load_chunks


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


def test_semantic_search_returns_best_match_first(indexed):
    matches = search.semantic_search("where is my box?", indexed)
    # PASSWORD scores 0, so the minimum score removes it.
    assert [chunk for chunk, _ in matches] == [PARCEL, MIXED]
    assert [score for _, score in matches] == pytest.approx([1, 0.7071], abs=0.001)


def test_semantic_search_respects_the_limit(indexed):
    assert len(search.semantic_search("where is my box?", indexed, limit=1)) == 1


def test_indexing_again_replaces_the_old_chunks(indexed):
    search.build_index([PARCEL], indexed)
    assert len(search.semantic_search("where is my box?", indexed, min_score=-1)) == 1


def test_keyword_search_finds_an_exact_code(indexed):
    assert search.keyword_search("What does E47 mean?", indexed)[0] == MIXED


def test_keyword_search_matches_other_forms_of_a_word(indexed):
    # "passwords" and "password" share a stem.
    assert search.keyword_search("passwords", indexed) == [PASSWORD]


# Characters with a special meaning in a search query must not break the search.
@pytest.mark.parametrize("question", ["", "what is the", "?!", '" OR (', "zebra's & | <->"])
def test_keyword_search_returns_nothing_without_a_match(indexed, question):
    assert search.keyword_search(question, indexed) == []


def test_fuse_worked_out_by_hand():
    a, b, c, d = "ABCD"
    # The example from the guide. B: 1/61 + 1/62 beats A: 1/63 + 1/61.
    assert search.fuse([[b, d, a], [a, b, c]], limit=4) == [b, a, d, c]


def test_hybrid_search_finds_what_meaning_alone_misses(indexed):
    question = "E47"  # its fake vector is far from every chunk
    assert search.semantic_search(question, indexed) == []
    assert search.hybrid_search(question, indexed) == [MIXED]


def test_unrelated_question_returns_nothing(indexed):
    assert search.hybrid_search("Who will win the election?", indexed) == []


@pytest.mark.parametrize(
    "reply, expected",
    [
        ("3, 1, 2", [MIXED, PARCEL, PASSWORD]),
        ("3", [MIXED, PARCEL, PASSWORD]),  # left some out: they keep their old order
        ("9, 2, 2", [PASSWORD, PARCEL, MIXED]),  # a made-up number and a repeat
        ("I am not sure.", [PARCEL, PASSWORD, MIXED]),  # no numbers: nothing changes
    ],
)
def test_rerank_survives_any_reply(monkeypatch, reply, expected):
    monkeypatch.setattr(search, "ask", lambda prompt: reply)
    assert search.rerank("question", [PARCEL, PASSWORD, MIXED]) == expected


def test_check_reports_every_question(indexed, monkeypatch, capsys):
    monkeypatch.setattr(search, "ask", lambda prompt: "1")
    search.check(indexed)
    printed = capsys.readouterr().out
    for case in json.loads(Path("data/questions.json").read_text()):
        assert case["question"] in printed


def test_every_expected_answer_is_a_real_section():
    # Guards the data files: a typo here would make `check` fail for no real reason.
    headings = {chunk.source.split(": ")[1] for chunk in load_chunks()}
    for case in json.loads(Path("data/questions.json").read_text()):
        assert case["expected"] is None or case["expected"] in headings
