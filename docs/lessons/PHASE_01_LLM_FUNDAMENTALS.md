# Phase 1: LLM Fundamentals

> **Status: built.** Knowledge checks: **pending**.
> Guide to the whole journey: [MASTER_LEARNING_GUIDE.md](../MASTER_LEARNING_GUIDE.md).
> Previous: [Phase 0](PHASE_00_ENGINEERING_FOUNDATIONS.md). Next: [Phase 2](PHASE_02_SEMANTIC_SEARCH.md).

This phase is about the model itself: how to call it, what it reads, and how much it can read.

| Concept | Status |
|---|---|
| 1.1 LLM API integration | Built and run against the real API |
| 1.2 Tokens (curriculum concept 1) | Built and tested |
| 1.3 Context windows (curriculum concept 2) | Built and tested |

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

#### The code

Read [`src/knowledge_assistant/llm.py`](../../src/knowledge_assistant/llm.py). Its comments
explain each step. In short, `send()` does four things:

1. **Checks the question**, so a blank or oversized one never costs money.
2. **Picks the model:** the argument, then `OPENAI_MODEL`, then the default.
3. **Sends the request.** This is the only step that uses the network and costs money.
4. **Returns the response:** the text, and how many tokens it used.

`ask()` calls `send()` and returns only the text. `main()` is the terminal demo.

**Models retire.** This project began with `gpt-4.1-mini`, which OpenAI shuts down on 14 January
2027. The default is now its recommended replacement, `gpt-6-luna`. Because the name lives in one
constant, that was a one-line change.

#### API keys, safely

| Do | Don't |
|---|---|
| Keep the key in `.env` (ignored by Git) | Write the key in a `.py` file |
| Commit `.env.example` with no value | Commit `.env` or paste the key in chat or docs |
| Read it with the environment | Print it or log it |

`uv run --env-file .env ...` loads `.env` into the environment for that one command.
No extra library is needed.

#### The tests

Read [`tests/test_llm.py`](../../tests/test_llm.py). The tests swap the real OpenAI client for a
fake one that records each request and always answers `"Paris"`. They are free, fast and
repeatable, and they check that:

- the question and the right model are sent, and the text comes back
- a blank question is rejected before any call
- a missing key raises an error

### Simple examples

**1. From the terminal.** A real run from this project (made with the earlier model,
`gpt-4.1-mini`; the demo now also prints token usage):

```text
$ uv run --env-file .env python -m knowledge_assistant.llm "In one sentence, what is an API key?"
An API key is a unique code used to identify and authenticate a user or application accessing an API.
```

Your wording may differ, because the model generates a new answer each time.

**2. From Python.** Later modules will import the function and call it, for example
`ask("What is SQL?")`. Pass `model="..."` to choose a different model for one call.

**3. Which model is used?**

| `model` argument | `OPENAI_MODEL` | Model used |
|---|---|---|
| not given | not set | `gpt-6-luna` (the default) |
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
- **In our application.** `llm.py` is the only place that talks to a chat model, so a change of model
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
   `send()` and watch it pass. Undo both edits afterwards: this is practice, not a project decision.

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

### What

A **token** is a piece of text that the model reads or writes: a word, part of a word, or
punctuation. Each piece has a number, and the model only ever sees the numbers. A **tokenizer**
does the splitting.

| Text | Split into tokens |
|---|---|
| `What is SQL?` | `What`, ` is`, ` SQL`, `?` |
| `Where is order ORD-20931-XZ?` | `Where`, ` is`, ` order`, ` ORD`, `-`, `209`, `31`, `-X`, `Z`, `?` |

The first has 3 words and 4 tokens. The second has 4 words and 10 tokens, because codes and rare
words break into many pieces.

### Why

- **Cost.** You pay per token, for what you send *and* what you get back. Output costs more.
- **Limits.** Models limit tokens, not words or characters.

### How

```mermaid
flowchart LR
    T["Your text"] -->|tokenizer| N["Token numbers"] --> M["Model"] -->|new tokens| O["Answer"]
    N -.->|count x input price| C["Cost"]
    O -.->|count x output price| C
```

There are two ways to get a count, and we use both:

| | Estimate | Actual |
|---|---|---|
| **When** | Before sending | After the response |
| **From** | `tiktoken`, on your computer | `usage`, in the API response |
| **Good for** | Stopping a bad call early | Knowing what you were billed |

They will not match exactly. `tiktoken` lists no rules for `gpt-6-luna`, so we use a general set,
and the API adds a few tokens around your question.

**Reasoning tokens.** `gpt-6-luna` thinks before it writes. You never see that text, but it is
billed as output, so a one-line answer can use far more output tokens than it shows.

#### The code

Read [`tokens.py`](../../src/knowledge_assistant/tokens.py), then the end of `main()` in
[`llm.py`](../../src/knowledge_assistant/llm.py), which prints the estimate beside the actual count.
The tests are in [`test_tokens.py`](../../tests/test_tokens.py).

### Simple example

1,000 input tokens and 500 output tokens at $0.10 and $0.50 per million:
`(1,000 x 0.10 + 500 x 0.50) / 1,000,000` = **$0.00035**. Half the tokens, yet most of the cost, is
output.

### Connect

Tokens are the unit for everything that follows: the context budget (1.3), the size of a document
chunk (Phase 3), and the cost of an agent that calls the model many times (Phase 5).

### Exercises

1. Free: see how text splits. Try your name, some code and another language.
   ```bash
   uv run python -m knowledge_assistant.tokens "What is SQL?"
   ```
2. One small paid call: run the `ask` demo from 1.1. How far is the estimate from the actual count?
3. Work out the cost of 1,000 calls that each use 2,000 input and 300 output tokens. Check your
   answer with the `cost()` function.

### Knowledge check

Status: **pending**.

1. Why can a short sentence have more tokens than words?
2. Why do we estimate tokens before a call if the API reports the exact number afterwards?
3. A one-word answer was billed for 200 output tokens. What probably happened?

### Revision notes

- Token = a piece of text with a number. Rare words and codes split into many.
- You pay for input and output. Output costs more, and includes hidden reasoning.
- `tiktoken` estimates before. `usage` tells the truth after.

## 1.3 Context windows

### What

The **context window** is the most tokens a model can handle in one call. Everything shares it:
instructions, question, any text you supply, hidden reasoning and the answer.

### Why

- Text that does not fit is rejected.
- Text that does fit still costs money on every call.
- The important part can get lost among pages of unimportant text.

### How

`gpt-6-luna` has a window of about 1,050,000 tokens. We set our own much smaller budget:

| Limit | Tokens | What happens when it is reached |
|---|---|---|
| Our input limit | 8,000 | `check_budget()` raises an error, and nothing is sent |
| Our output limit | 10,000 | The API stops, and marks the response `incomplete` |

```mermaid
flowchart LR
    Q["Prompt"] --> B{"Over 8,000<br/>tokens?"}
    B -->|yes| E["Clear error<br/>nothing sent, no cost"]
    B -->|no| S["Send, with an output<br/>limit of 10,000"]
    S --> D{"Status?"}
    D -->|completed| A["Full answer"]
    D -->|incomplete| W["Answer plus a<br/>cut-off warning"]
```

With both limits, the most one call can cost is about $0.006.

#### The code

Read `check_budget()` in [`tokens.py`](../../src/knowledge_assistant/tokens.py) and `send()` in
[`llm.py`](../../src/knowledge_assistant/llm.py). The tests check a prompt just below, exactly at and
just above the limit, because mistakes usually hide at the edge.

### Simple example

A 300-page book is very roughly 100,000 tokens. It would fit in the model's window, but every
question about it would pay for the whole book again. Sending only the two pages that matter is
cheaper, and gives the model less to get lost in. Finding those pages is Phase 2.

### Connect

We cannot, or should not, send everything. That is why search (Phase 2), chunking and RAG (Phase 3)
and agent memory (Phase 5) exist.

### Exercises

1. Set `MAX_INPUT_TOKENS` to `3` and ask a question. Was anything sent? Change it back.
2. Set `MAX_OUTPUT_TOKENS` to `16` and ask for a long story (one small paid call). What do you see?
   Change it back.

### Knowledge check

Status: **pending**.

1. Why does a huge context window not remove the need for search?
2. Why does our code raise an error instead of cutting a long prompt down to size?
3. What shares the context window besides your question?

### Revision notes

- Context window = input + reasoning + output, in tokens, for one call.
- Fitting is not the same as being a good idea: cost and focus matter too.
- Check the input before sending. Check the status after.
