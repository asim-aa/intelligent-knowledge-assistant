"""Count tokens, estimate cost, and stop prompts that are too big.

See how a text is split, for free (nothing is sent to OpenAI):

    uv run python -m knowledge_assistant.tokens "What is SQL?"
"""

import sys

import tiktoken  # OpenAI's tokenizer library: it runs on your computer

# Our own limits, far below what the model allows (about 1 million tokens).
# They keep one call small and cheap. Raise them when a feature needs more.
MAX_INPUT_TOKENS = 8_000
# Room for the answer. It includes hidden "reasoning" tokens, which the model
# uses to think before it writes, and which are billed as output.
MAX_OUTPUT_TOKENS = 10_000

# US dollars per 1 million tokens for gpt-6-luna, checked on 2026-12-30.
INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.50


def split_tokens(text: str) -> list[str]:
    """Return the pieces of text that the tokenizer sees."""
    # An encoding is one set of splitting rules. The library has none listed for
    # gpt-6-luna, so we use a recent general one. That makes our counts
    # estimates: the count in the API response is the real one.
    # The first use downloads the rules (free), then they are kept on disk.
    encoding = tiktoken.get_encoding("o200k_base")
    # encode_ordinary turns text into token numbers. decode turns each one back.
    return [encoding.decode([number]) for number in encoding.encode_ordinary(text)]


def count_tokens(text: str) -> int:
    return len(split_tokens(text))


def cost(input_tokens: int, output_tokens: int = 0) -> float:
    """Return the price of a call in US dollars, at gpt-6-luna prices."""
    return (input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE) / 1_000_000


def check_budget(prompt: str) -> None:
    """Raise ValueError if the prompt is blank or over our input limit."""
    # strip() removes spaces, so "   " counts as empty.
    if not prompt.strip():
        raise ValueError("question must not be empty")
    count = count_tokens(prompt)
    # A clear error is better than quietly cutting text: the part we cut could be
    # the part that mattered.
    if count > MAX_INPUT_TOKENS:
        raise ValueError(f"prompt is about {count} tokens, over the limit of {MAX_INPUT_TOKENS}")


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or input("Text: ")
    print(" | ".join(split_tokens(text)))
    print(f"{len(text.split())} words, about {count_tokens(text)} tokens, ${cost(count_tokens(text)):.7f} to send")
