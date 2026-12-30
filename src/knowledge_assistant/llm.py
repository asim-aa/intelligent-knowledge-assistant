"""Ask an OpenAI model a question and get text back.

The flow: check the question, pick a model, send the request, return the text.
Run it from the project root (one small paid call):

    uv run --env-file .env python -m knowledge_assistant.llm "What is SQL?"
"""

import os  # reads environment variables
import sys  # reads the words typed after the command

# OpenAI is the client. OpenAIError is the base class of the SDK's errors, so
# catching it covers a missing key, a rejected request and a network failure.
from openai import OpenAI, OpenAIError

# Used when nothing else is chosen. Kept in one place so it is easy to change.
DEFAULT_MODEL = "gpt-4.1-mini"


def ask(question: str, model: str | None = None) -> str:
    """Send `question` to an OpenAI model and return its reply as text.

    The model is the `model` argument, else the OPENAI_MODEL environment
    variable, else DEFAULT_MODEL. The API key is read from OPENAI_API_KEY.
    """
    # Stop before spending money. strip() removes spaces, so "   " counts as empty.
    if not question.strip():
        raise ValueError("question must not be empty")

    # `or` takes the first value that is not empty: argument, environment, default.
    model = model or os.environ.get("OPENAI_MODEL") or DEFAULT_MODEL

    # With no arguments, the SDK finds OPENAI_API_KEY itself, so the key never
    # appears in our code. If the key is missing, this line raises OpenAIError.
    # The client is made here, not at the top of the file, so that importing this
    # module (as the tests do) needs no key.
    client = OpenAI()

    # The only line that uses the network and costs money. `input` is the prompt.
    # The model remembers nothing between calls: it sees only this text.
    response = client.responses.create(model=model, input=question)

    # The response also holds metadata. output_text is just the generated text.
    return response.output_text


def main() -> None:
    """Terminal demo: ask one question and print the answer."""
    # Words typed after the command become the question. With none, ask for one.
    # sys.argv[0] is the program itself, so the question starts at 1.
    question = " ".join(sys.argv[1:]) or input("Question: ")
    try:
        print(ask(question))
    except (ValueError, OpenAIError) as error:
        # Show expected failures as one line instead of a long traceback.
        sys.exit(f"Error: {error}")


# True only when this file is run directly, not when another module imports it.
if __name__ == "__main__":
    main()
