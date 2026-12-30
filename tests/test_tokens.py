"""Tests for knowledge_assistant.tokens. Free: tokens are counted on this computer."""

import pytest

from knowledge_assistant import tokens


def test_split_pieces_join_back_into_the_same_text():
    text = "Where is order ORD-20931-XZ?"
    assert "".join(tokens.split_tokens(text)) == text


def test_an_unusual_word_is_several_tokens():
    assert tokens.count_tokens("order") == 1
    assert tokens.count_tokens("antidisestablishmentarianism") > 1


def test_cost_charges_input_and_output_at_their_own_prices():
    # One million of each costs exactly the two listed prices.
    assert tokens.cost(1_000_000, 1_000_000) == pytest.approx(
        tokens.INPUT_PRICE + tokens.OUTPUT_PRICE
    )


# Below, at and above the limit. Mistakes usually hide right at the edge.
@pytest.mark.parametrize("count, allowed", [(4, True), (5, True), (6, False)])
def test_budget_edges(monkeypatch, count, allowed):
    monkeypatch.setattr(tokens, "MAX_INPUT_TOKENS", 5)
    prompt = " a" * count  # " a" is exactly one token
    assert tokens.count_tokens(prompt) == count
    if allowed:
        tokens.check_budget(prompt)
    else:
        with pytest.raises(ValueError):
            tokens.check_budget(prompt)
