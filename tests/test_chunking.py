"""Tests for knowledge_assistant.chunking. Free: nothing is sent to OpenAI."""

from pathlib import Path

from knowledge_assistant.chunking import MAX_CHUNK_TOKENS, load_chunks, split_document, split_section
from knowledge_assistant.tokens import count_tokens


def test_each_section_becomes_a_chunk_that_names_its_source():
    document = "# Shop\n\nWelcome.\n\n## Returns\n\nWithin 30 days.\n\n## Empty\n"
    chunks = split_document("shop.md", document)
    assert [(chunk.source, chunk.text) for chunk in chunks] == [
        ("shop.md: Introduction", "Shop > Introduction\nWelcome."),
        ("shop.md: Returns", "Shop > Returns\nWithin 30 days."),
    ]


def test_long_text_is_split_with_one_sentence_of_overlap():
    # Each sentence is 3 tokens, so a limit of 6 fits two of them.
    assert split_section("One two. Three four. Five six.", 6) == [
        "One two. Three four.",
        "Three four. Five six.",
    ]


def test_one_sentence_over_the_limit_is_kept_whole():
    long = "word " * 20 + "end."
    assert split_section(f"Short. {long} Short.", 5) == ["Short.", long, "Short."]


def test_real_documents_lose_no_text_and_respect_the_limit():
    chunks = load_chunks()
    everything = " ".join(chunk.text for chunk in chunks)
    for path in Path("data/documents").glob("*.md"):
        for line in path.read_text().splitlines():
            for sentence in line.lstrip("# ").split(". "):
                assert sentence in everything
    for chunk in chunks:
        body = chunk.text.partition("\n")[2]
        assert count_tokens(body) <= MAX_CHUNK_TOKENS
