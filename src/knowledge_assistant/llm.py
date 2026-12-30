"""Ask an OpenAI model a question and get text back."""

import os
import sys

from openai import OpenAI, OpenAIError

DEFAULT_MODEL = "gpt-4.1-mini"


def ask(question: str, model: str | None = None) -> str:
    """Send `question` to an OpenAI model and return its reply as text.

    The model is the `model` argument, else the OPENAI_MODEL environment
    variable, else DEFAULT_MODEL. The API key is read from OPENAI_API_KEY.
    """
    if not question.strip():
        raise ValueError("question must not be empty")
    model = model or os.environ.get("OPENAI_MODEL") or DEFAULT_MODEL
    client = OpenAI()  # Reads OPENAI_API_KEY from the environment.
    response = client.responses.create(model=model, input=question)
    return response.output_text


def main() -> None:
    question = " ".join(sys.argv[1:]) or input("Question: ")
    try:
        print(ask(question))
    except (ValueError, OpenAIError) as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
