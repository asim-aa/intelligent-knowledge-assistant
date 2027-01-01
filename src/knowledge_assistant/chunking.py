"""Split documents into chunks: pieces small enough to search for and to cite.

A document is a Markdown file that starts with "# Title" and has "## Heading"
sections. Each section becomes one chunk, or several if it is long.
"""

import re
from dataclasses import dataclass
from pathlib import Path

from knowledge_assistant.tokens import count_tokens

# The most tokens in one chunk, not counting its title and heading. Small enough to be
# about one idea, large enough to make sense alone. This is a starting value: change
# it, run `index` and `check` again, and compare.
MAX_CHUNK_TOKENS = 120


@dataclass(frozen=True)  # frozen: cannot be changed, so it can be a dictionary key
class Chunk:
    source: str  # where it came from, for example "returns.md: Late returns"
    text: str


def split_section(body: str, max_tokens: int) -> list[str]:
    """Split text between sentences, so that no piece is over `max_tokens`."""
    pieces, current = [], []
    # Split at a space that follows . ! or ? so the punctuation stays with its sentence.
    for sentence in re.split(r"(?<=[.!?])\s+", body.strip()):
        if current and count_tokens(" ".join([*current, sentence])) > max_tokens:
            pieces.append(" ".join(current))
            # Overlap: start the next piece with the last sentence of this one, so an
            # idea that crosses the boundary is not cut in half.
            current = current[-1:]
            if count_tokens(" ".join([*current, sentence])) > max_tokens:
                current = []  # no room for the overlap
        current.append(sentence)
    # One sentence longer than the limit stays whole: it is the only way to go over.
    return [*pieces, " ".join(current)]


def split_document(name: str, document: str, max_tokens: int = MAX_CHUNK_TOKENS) -> list[Chunk]:
    first, *sections = re.split(r"^## ", document, flags=re.MULTILINE)
    title, _, intro = first.removeprefix("# ").partition("\n")
    chunks = []
    # Text between the title and the first heading is treated as a section too.
    for section in [f"Introduction\n{intro}", *sections]:
        heading, _, body = section.partition("\n")
        if not body.strip():
            continue
        for piece in split_section(body, max_tokens):
            # Title and heading are repeated in every chunk. Without them, a piece such
            # as "It does not cover limescale" would not say what "it" is.
            chunks.append(Chunk(f"{name}: {heading}", f"{title} > {heading}\n{piece}"))
    return chunks


def load_chunks(folder: str = "data/documents") -> list[Chunk]:
    return [
        chunk
        for path in sorted(Path(folder).glob("*.md"))
        for chunk in split_document(path.name, path.read_text())
    ]
