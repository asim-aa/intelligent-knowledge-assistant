# Phase 1: LLM Fundamentals

> **Status: in progress.** Knowledge check for 1.1: **pending**.
> Guide to the whole journey: [MASTER_LEARNING_GUIDE.md](../MASTER_LEARNING_GUIDE.md).
> Previous: [Phase 0](PHASE_00_ENGINEERING_FOUNDATIONS.md).

This phase is about the model itself: how to call it, what it reads, and how much it can read.

| Concept | Status |
|---|---|
| 1.1 LLM API integration | Built and run against the real API |
| 1.2 Tokens (curriculum concept 1) | Planned, not started |
| 1.3 Context windows (curriculum concept 2) | Planned, not started |

## 1.1 LLM API integration

This concept adds one capability: send a question to an OpenAI model and get text back.
There is no retrieval, no embeddings and no agent yet.

### What

An **LLM API** lets your program use a language model that runs on someone else's
computers. Your code sends a request over the internet and receives a response. You do
not download or run the model.

Three terms:

- **Prompt:** the text you send to the model. Here, the question. The model sees only
  the prompt, nothing else about your project.
- **Inference:** the model producing output from a prompt. The model is already trained;
  inference does not teach it anything. Each call is independent and remembers nothing.
- **API key:** a secret string that tells the provider which account to bill. Anyone who
  has it can spend your money.

### Why

- A hosted model needs no GPU and no setup, and is far more capable than what a laptop can run.
- Every later feature (RAG, agents, evaluations) is built from this one step: send a
  prompt, receive text.
- Calls cost money and need a secret, so how you handle them matters from day one:
  keep keys out of code and Git, make the model a setting, and test without real calls.

### How

#### Request and response

```mermaid
sequenceDiagram
    participant You as Terminal
    participant Code as llm.ask()
    participant API as OpenAI API
    You->>Code: question
    Code->>Code: check question, pick model, read key
    Code->>API: HTTPS request (key, model, prompt)
    API->>API: inference
    API-->>Code: response
    Code-->>You: generated text
```

#### The code: `src/knowledge_assistant/llm.py`

```python
import os
import sys

from openai import OpenAI, OpenAIError
```
Lines 1-2 import standard-library modules: `os` reads environment variables, `sys`
reads command-line arguments. Line 3 imports the OpenAI client and its base error class.

```python
DEFAULT_MODEL = "gpt-4.1-mini"
```
The model used when nothing else is chosen. A named constant keeps it in one place.

```python
def ask(question: str, model: str | None = None) -> str:
```
One function. It takes the question and an optional model name, and returns text.

```python
    if not question.strip():
        raise ValueError("question must not be empty")
```
Rejects blank input before spending money. `strip()` removes spaces, so `"   "` counts as empty.

```python
    model = model or os.environ.get("OPENAI_MODEL") or DEFAULT_MODEL
```
**Configurable model.** The first available value wins: the argument, then the
`OPENAI_MODEL` environment variable, then the default. `or` skips empty values.

```python
    client = OpenAI()  # Reads OPENAI_API_KEY from the environment.
```
Creates the client. With no arguments, the SDK looks up `OPENAI_API_KEY` itself, so the
key never appears in our code. If it is missing, this line raises `OpenAIError` and
nothing is sent. The client is made inside the function, not at import time, so
importing the module needs no key.

```python
    response = client.responses.create(model=model, input=question)
```
**The API call.** This is the only line that goes over the network, and the only one that
costs money. `input` is the prompt.

```python
    return response.output_text
```
The response object holds much metadata. `output_text` is the generated text as a string.

```python
def main() -> None:
    question = " ".join(sys.argv[1:]) or input("Question: ")
```
The terminal demo. Words typed after the command become the question. With none, it asks.

```python
    try:
        print(ask(question))
    except (ValueError, OpenAIError) as error:
        sys.exit(f"Error: {error}")
```
Prints the answer. Known failures (blank question, missing key, rejected request) become a
one-line message instead of a long traceback.

```python
if __name__ == "__main__":
    main()
```
Runs `main()` only when the file is started directly, not when another module imports it.

#### API keys, safely

| Do | Don't |
|---|---|
| Keep the key in `.env` (ignored by Git) | Write the key in a `.py` file |
| Commit `.env.example` with no value | Commit `.env` or paste the key in chat or docs |
| Read it with the environment | Print it or log it |

`uv run --env-file .env ...` loads `.env` into the environment for that one command.
No extra library is needed.

#### The tests: `tests/test_llm.py`

The tests replace `OpenAI` with `FakeOpenAI`, a class that records what it was given and
returns `"Paris"`. They check that the text is returned, that the question and default
model are sent, that the environment and argument choose the model (argument wins), that a
blank question is rejected before any call, and that a missing key raises `OpenAIError`.
None of them touch the network, so they are free and fast.

The fake, explained:

```python
class FakeOpenAI:
    calls: list[dict] = []

    def __init__(self):
        self.responses = self

    def create(self, **kwargs):
        FakeOpenAI.calls.append(kwargs)
        return type("FakeResponse", (), {"output_text": "Paris"})()
```
- `calls` is a list that remembers every request, so a test can check what was sent.
- `self.responses = self` lets `client.responses.create(...)` work, because our code calls
  `create` through `.responses`.
- `**kwargs` collects the named arguments (`model`, `input`) into a dictionary.
- The last line builds a tiny object with one attribute, `output_text`, which is all `ask()` reads.

```python
@pytest.fixture
def fake_client(monkeypatch):
    FakeOpenAI.calls = []
    monkeypatch.setattr(llm, "OpenAI", FakeOpenAI)
    monkeypatch.delenv("OPENAI_MODEL", raising=False)
    return FakeOpenAI
```
- A **fixture** is setup that pytest runs before each test that names it as an argument.
- `monkeypatch.setattr` swaps the real client for the fake, and undoes the swap after the test.
- `delenv` removes `OPENAI_MODEL`, so your own settings cannot change the test results.

### Simple examples

**1. From the terminal.** A real run from this project:

```text
$ uv run --env-file .env python -m knowledge_assistant.llm "In one sentence, what is an API key?"
An API key is a unique code used to identify and authenticate a user or application accessing an API.
```

Your wording may differ, because the model generates a new answer each time.

**2. From Python.** This is how later modules will use it. Save it as a file and run it with
`uv run --env-file .env python <file>`. Each call is a paid call:

```python
from knowledge_assistant.llm import ask

print(ask("What is SQL?"))                         # default model
print(ask("What is SQL?", model="another-model"))  # model chosen for this call only
```

**3. Which model is used?**

| `model` argument | `OPENAI_MODEL` | Model used |
|---|---|---|
| not given | not set | `gpt-4.1-mini` (the default) |
| not given | `model-a` | `model-a` |
| `model-b` | `model-a` | `model-b` |

**4. When something is wrong.** Neither of these sends a request, so neither costs anything:

| Problem | What you see |
|---|---|
| No API key | `Error: Missing credentials. ...` |
| Question made only of spaces | `Error: question must not be empty` |

### Connect

- **Builds on Phase 0.** The package holds `llm.py`, uv locked the OpenAI library, `.gitignore`
  protects the key, and pytest runs the tests.
- **In our application.** `ask()` is the only place that talks to a model, so a change of model
  or provider happens in one file.
- **What it cannot do yet.** It knows nothing about your documents or data, remembers no earlier
  question, and can be confidently wrong.

| Later phase (planned) | What it adds around this call |
|---|---|
| 2 Semantic search | Finds the text that is relevant to the question |
| 3 RAG | Puts that text in the prompt, so answers come from your sources |
| 4 Database tools | Lets the model request a checked database query |
| 5 AI agents | Repeats the call in a loop until the task is done |
| 6 Evaluation | Measures how often the answers are right |

### Exercises

#### Try it

1. Copy the template and add your key (do this yourself; never paste the key anywhere):
   ```bash
   cp .env.example .env      # then edit .env and set OPENAI_API_KEY=
   ```
2. Ask a question (this is one small paid call):
   ```bash
   uv run --env-file .env python -m knowledge_assistant.llm "In one sentence, what is an API key?"
   ```
3. Ask the same thing twice. Are the answers identical? Why might they differ?
4. Add `OPENAI_MODEL=<another model name>` to `.env` and repeat. Did the answer change?
5. Run `uv run pytest -v`, then change `"Paris"` in the fake to `"Rome"`. Which tests fail,
   and why do they still need no key? Change it back.

#### Implement and test

6. **Test a blank setting.** Add a test that sets `OPENAI_MODEL` to an empty string with
   `monkeypatch.setenv` and checks that `llm.DEFAULT_MODEL` is used. Which word in the
   model-selection line makes it pass?
7. **Add a rule, test first.** Write a test that expects `ValueError` for a question longer than
   2,000 characters, and that no call was made. Run it and watch it fail. Then add the check to
   `ask()` and watch it pass. Undo both edits afterwards: this is practice, not a project decision.

### Knowledge check

Status: **pending**. Answers are not written here. Results are recorded in
[PROGRESS.md](../../PROGRESS.md).

1. Where does inference happen, and why does your code never contain the model itself?
2. Why is the API key read from the environment instead of written in `llm.py`?
3. Why do the tests use a fake client, and what can they not tell you about the real service?

### Revision notes

- An LLM API = send a prompt over HTTPS, receive generated text. The model runs remotely.
- Prompt = input text. Inference = the model generating from it. Calls are stateless.
- The API key is a billing secret: keep it in `.env`, out of code and Git.
- Model order of choice: argument, then `OPENAI_MODEL`, then `DEFAULT_MODEL`.
- `OpenAI()` reads the key itself; create it inside the function, not at import.
- Mock the client in tests: free, fast and repeatable, but they do not prove the real API works.

## 1.2 Tokens

**Planned, not started.** The full section is added here when we reach it. The plan is in the
[master guide](../MASTER_LEARNING_GUIDE.md#1-tokens).

## 1.3 Context windows

**Planned, not started.** The full section is added here when we reach it. The plan is in the
[master guide](../MASTER_LEARNING_GUIDE.md#2-context-windows).
