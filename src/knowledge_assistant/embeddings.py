"""Turn text into vectors (lists of numbers) and compare them."""

import math

from openai import OpenAI

# The question and the stored passages must use the same model: each model has its
# own number space, so vectors from two models cannot be compared.
EMBEDDING_MODEL = "text-embedding-3-small"
DIMENSIONS = 1536  # how many numbers this model returns for every text


def embed(texts: list[str]) -> list[list[float]]:
    """Return one vector per text, in the same order. This is a paid call."""
    client = OpenAI()  # reads OPENAI_API_KEY, as in llm.py
    # One request can carry many texts, which is faster than one request each.
    response = client.embeddings.create(model=EMBEDDING_MODEL, input=texts)
    return [item.embedding for item in response.data]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Compare the direction of two vectors: 1 is the same, 0 is unrelated."""
    # sumprod multiplies the numbers pair by pair and adds up the results. It is
    # large when both vectors are high in the same places.
    # hypot is a vector's length. Dividing by both lengths leaves only direction.
    return math.sumprod(a, b) / (math.hypot(*a) * math.hypot(*b))
