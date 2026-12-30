"""Find passages by meaning. Run from the project root (small paid calls):

    uv run --env-file .env python -m knowledge_assistant.search index
    uv run --env-file .env python -m knowledge_assistant.search "My parcel is broken"
    uv run --env-file .env python -m knowledge_assistant.search check

`index` embeds and saves the passages: run it first, and again if they change.
`check` asks the questions in data/questions.json and marks the results.
"""

import json
import os
import sys
from pathlib import Path

from openai import OpenAIError

from knowledge_assistant.embeddings import embed
from knowledge_assistant.store import Match, PostgresStore, SQLiteStore

# Weaker matches than this are dropped, so an unrelated question can return nothing.
# 0.3 is a starting guess. Run `check` and adjust it to the scores you see.
MIN_SCORE = 0.3


def open_store() -> SQLiteStore | PostgresStore:
    """Use PostgreSQL if DATABASE_URL is set, otherwise a local SQLite file."""
    url = os.environ.get("DATABASE_URL")
    return PostgresStore(url) if url else SQLiteStore("knowledge.db")


def build_index(passages: list[str], store: SQLiteStore | PostgresStore) -> None:
    # zip pairs each passage with its vector.
    store.replace(list(zip(passages, embed(passages))))


def search(
    question: str,
    store: SQLiteStore | PostgresStore,
    limit: int = 3,
    min_score: float = MIN_SCORE,
) -> list[Match]:
    """Return up to `limit` passages that score at least `min_score`, best first."""
    # The question becomes a vector too, so it can be compared with the passages.
    [vector] = embed([question])
    return [(text, score) for text, score in store.search(vector, limit) if score >= min_score]


def check(store: SQLiteStore | PostgresStore) -> None:
    """Ask every test question and show whether the best match is the right one."""
    cases = json.loads(Path("data/questions.json").read_text())
    passed = 0
    for case in cases:
        # min_score=-1 keeps everything, so we also see the scores that are too low.
        [(text, score)] = search(case["question"], store, limit=1, min_score=-1)
        if case["expected"] is None:  # nothing in our passages answers this one
            ok = score < MIN_SCORE
        else:
            ok = score >= MIN_SCORE and text.startswith(case["expected"])
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {score:.2f}  {case['question']}  ->  {text[:40]}")
    print(f"{passed} of {len(cases)} passed (minimum score {MIN_SCORE})")


def main() -> None:
    request = " ".join(sys.argv[1:]) or input("Question: ")
    store = open_store()
    try:
        if request == "index":
            passages = Path("data/passages.txt").read_text().splitlines()
            build_index(passages, store)
            print(f"Saved {len(passages)} passages.")
        elif request == "check":
            check(store)
        else:
            matches = search(request, store)
            for text, score in matches:
                print(f"{score:.2f}  {text}")
            if not matches:
                print(f"Nothing scored {MIN_SCORE} or more. (Have you run `index`?)")
    except OpenAIError as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
