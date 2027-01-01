"""Find chunks by meaning and by keyword. Run from the project root (small paid calls):

    uv run --env-file .env python -m knowledge_assistant.search index
    uv run --env-file .env python -m knowledge_assistant.search "My parcel is broken"
    uv run --env-file .env python -m knowledge_assistant.search check

`index` chunks, embeds and saves data/documents: run it first, and again if they change.
`check` compares the search methods on the questions in data/questions.json.
"""

import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

from openai import OpenAIError

from knowledge_assistant.chunking import Chunk, load_chunks
from knowledge_assistant.embeddings import embed
from knowledge_assistant.llm import ask
from knowledge_assistant.store import Match, PostgresStore, SQLiteStore, Store

# Weaker matches than this are dropped, so an unrelated question can return nothing.
# 0.3 is a starting guess. Run `check` and adjust it to the scores you see.
MIN_SCORE = 0.3

# How many chunks each method passes on before they are merged or reranked. More gives
# the right chunk a better chance of being there, and gives the reranker more to read.
CANDIDATES = 10

# Words found in almost any question. Matching on them would only add noise.
STOP_WORDS = set(
    "a about after an and are at be can could do does for from get has have how i if in is it "
    "long me my of on or should that the there this to was what when where which who why will "
    "with would you your".split()
)


def open_store() -> Store:
    """Use PostgreSQL if DATABASE_URL is set, otherwise a local SQLite file."""
    url = os.environ.get("DATABASE_URL")
    return PostgresStore(url) if url else SQLiteStore("knowledge.db")


def build_index(chunks: list[Chunk], store: Store) -> None:
    # zip pairs each chunk with its vector.
    store.replace(list(zip(chunks, embed([chunk.text for chunk in chunks]))))


def semantic_search(
    question: str, store: Store, limit: int = 3, min_score: float = MIN_SCORE
) -> list[Match]:
    """Find chunks with a similar meaning that score at least `min_score`, best first."""
    # The question becomes a vector too, so it can be compared with the chunks.
    [vector] = embed([question])
    return [(chunk, score) for chunk, score in store.search(vector, limit) if score >= min_score]


def keyword_search(question: str, store: Store, limit: int = 3) -> list[Chunk]:
    """Find chunks that share words with the question, best first."""
    words = [word for word in re.findall(r"[a-z0-9]+", question.lower()) if word not in STOP_WORDS]
    return store.keyword_search(words, limit) if words else []


def fuse(rankings: list[list[Chunk]], limit: int) -> list[Chunk]:
    """Merge rankings with reciprocal rank fusion (RRF)."""
    # Only positions are used. The two methods' scores are on different scales, so
    # adding them would be meaningless. 60 is the value from the original paper.
    scores = defaultdict(float)
    for ranking in rankings:
        for position, chunk in enumerate(ranking, start=1):
            scores[chunk] += 1 / (60 + position)
    return sorted(scores, key=scores.get, reverse=True)[:limit]


def hybrid_search(question: str, store: Store, limit: int = 3) -> list[Chunk]:
    """Search by meaning and by keyword, then merge the two rankings."""
    by_meaning = [chunk for chunk, _ in semantic_search(question, store, CANDIDATES)]
    return fuse([by_meaning, keyword_search(question, store, CANDIDATES)], limit)


def rerank(question: str, chunks: list[Chunk], limit: int = 3) -> list[Chunk]:
    """Ask the model to read each chunk beside the question and reorder them."""
    if len(chunks) < 2:
        return chunks  # nothing to reorder, so do not pay for a call
    numbered = "\n\n".join(f"[{n}] {chunk.text}" for n, chunk in enumerate(chunks, start=1))
    reply = ask(
        "Rank these passages by how well they answer the question. Reply with their numbers "
        f"only, best first, separated by commas.\n\nQuestion: {question}\n\n{numbered}"
    )
    # The reply is free text, so keep only real passage numbers. Any the model left out
    # go at the end in their old order. dict.fromkeys removes repeats and keeps order.
    wanted = [int(n) for n in re.findall(r"\d+", reply) if 1 <= int(n) <= len(chunks)]
    order = dict.fromkeys([*wanted, *range(1, len(chunks) + 1)])
    return [chunks[n - 1] for n in order][:limit]


def check(store: Store) -> None:
    """Show where each method ranks the right chunk in its top 3, for every test question."""
    cases = json.loads(Path("data/questions.json").read_text())
    methods = ["meaning", "keyword", "hybrid", "reranked"]
    first, top3 = dict.fromkeys(methods, 0), dict.fromkeys(methods, 0)
    print("score", *(f"{name:>8}" for name in methods), " question")
    for case in cases:
        question, expected = case["question"], case["expected"]
        # min_score=-1 keeps everything, so we also see the scores that are too low.
        best = semantic_search(question, store, limit=1, min_score=-1)
        if not best:
            sys.exit("The index is empty. Run `index` first.")
        candidates = hybrid_search(question, store, CANDIDATES)
        results = {
            "meaning": [chunk for chunk, _ in semantic_search(question, store)],
            "keyword": keyword_search(question, store),
            "hybrid": candidates[:3],
            "reranked": rerank(question, candidates),
        }
        cells = []
        for name, chunks in results.items():
            if expected is None:  # no document answers this, so "none" is the right result
                cells.append("found" if chunks else "none")
                continue
            hits = [n for n, c in enumerate(chunks, 1) if c.source.endswith(f": {expected}")]
            cells.append(str(hits[0]) if hits else "miss")
            first[name] += hits[:1] == [1]
            top3[name] += bool(hits)
        print(f"{best[0][1]:5.2f}", *(f"{cell:>8}" for cell in cells), f" {question}")
    total = sum(case["expected"] is not None for case in cases)
    print("first", *(f"{f'{first[name]}/{total}':>8}" for name in methods))
    print("top 3", *(f"{f'{top3[name]}/{total}':>8}" for name in methods))


def main() -> None:
    request = " ".join(sys.argv[1:]) or input("Question: ")
    store = open_store()
    try:
        if request == "index":
            chunks = load_chunks()
            build_index(chunks, store)
            print(f"Saved {len(chunks)} chunks.")
        elif request == "check":
            check(store)
        else:
            chunks = hybrid_search(request, store)
            for chunk in chunks:
                print(f"[{chunk.source}]\n{chunk.text}\n")
            if not chunks:
                print("Nothing relevant found. (Have you run `index`?)")
    except (RuntimeError, OpenAIError) as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
