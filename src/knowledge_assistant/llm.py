"""Ask an OpenAI model a question and get text back.

The flow: check the question, pick a model, send the request, read the response.
Run it from the project root (one small paid call):

    uv run --env-file .env python -m knowledge_assistant.llm "What is SQL?"
"""

import os  # reads environment variables
import sys  # reads the words typed after the command

# OpenAI is the client. OpenAIError is the base class of the SDK's errors, so
# catching it covers a missing key, a rejected request and a network failure.
from openai import OpenAI, OpenAIError
from openai.types.responses import Response

from knowledge_assistant.tokens import MAX_OUTPUT_TOKENS, check_budget, cost, count_tokens

# Used when nothing else is chosen. Kept in one place so it is easy to change.
DEFAULT_MODEL = "gpt-6-luna"


def send(question: str, model: str | None = None) -> Response:
    """Send `question` to an OpenAI model and return the whole response.

    The model is the `model` argument, else the OPENAI_MODEL environment
    variable, else DEFAULT_MODEL. The API key is read from OPENAI_API_KEY.
    """
    # Stop before spending money: raises ValueError if the question is blank or too long.
    check_budget(question)

    # `or` takes the first value that is not empty: argument, environment, default.
    model = model or os.environ.get("OPENAI_MODEL") or DEFAULT_MODEL

    # With no arguments, the SDK finds OPENAI_API_KEY itself, so the key never
    # appears in our code. If the key is missing, this line raises OpenAIError.
    # The client is made here, not at the top of the file, so that importing this
    # module (as the tests do) needs no key.
    client = OpenAI()

    # The only line that uses the network and costs money. `input` is the prompt.
    # The model remembers nothing between calls: it sees only this text.
    # max_output_tokens stops a runaway answer, and so caps what one call can cost.
    return client.responses.create(
        model=model, input=question, max_output_tokens=MAX_OUTPUT_TOKENS
    )


def ask(question: str, model: str | None = None) -> str:
    """Send `question` to an OpenAI model and return only the generated text."""
    response = send(question, model)
    # Other code uses this text, so half an answer must not look like a whole one.
    if response.status == "incomplete":
        raise RuntimeError("the answer was cut off at the output limit")
    return response.output_text


def main() -> None:
    """Terminal demo: ask one question, then print the answer and what it used."""
    # Words typed after the command become the question. With none, ask for one.
    # sys.argv[0] is the program itself, so the question starts at 1.
    question = " ".join(sys.argv[1:]) or input("Question: ")
    try:
        response = send(question)
    except (ValueError, OpenAIError) as error:
        # Show expected failures as one line instead of a long traceback.
        sys.exit(f"Error: {error}")

    print(response.output_text)
    # "incomplete" means the model hit max_output_tokens before it finished.
    if response.status == "incomplete":
        print("[The answer was cut off at the output limit.]")
    # `usage` is the real count, and what you are billed for. It is usually a little
    # above our estimate, because the API wraps the question in a message.
    used = response.usage
    print(f"[Input: about {count_tokens(question)} tokens estimated, {used.input_tokens} actual]")
    print(f"[Output: {used.output_tokens} tokens. Cost at gpt-6-luna prices: "
          f"${cost(used.input_tokens, used.output_tokens):.6f}]")


# True only when this file is run directly, not when another module imports it.
if __name__ == "__main__":
    main()
