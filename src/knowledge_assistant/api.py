"""Serve the assistant over HTTP. Run from the project root, after `search index`:

    uv run --env-file .env uvicorn knowledge_assistant.api:app

Then open http://127.0.0.1:8000/docs to try it in the browser. There is no login, so
keep it on this computer: anyone who can reach it can spend your OpenAI credit.
"""

from contextlib import closing

from fastapi import FastAPI, HTTPException
from openai import OpenAIError
from pydantic import BaseModel

from knowledge_assistant.rag import answer
from knowledge_assistant.search import open_store

app = FastAPI(title="Knowledge Assistant")


# These classes describe the JSON that goes in and out. FastAPI uses them to reject
# requests of the wrong shape (status 422) and to write the /docs page.
class Question(BaseModel):
    question: str


class Source(BaseModel):
    number: int
    source: str
    text: str


class Reply(BaseModel):
    answer: str
    sources: list[Source]


# A plain `def`, not `async def`: FastAPI then runs it in a separate thread, so one slow
# model call does not block other requests.
@app.post("/ask")
def ask_question(request: Question) -> Reply:
    # Open a store for each request, because a SQLite connection belongs to one thread.
    # closing() closes the connection even if something fails.
    store = open_store()
    with closing(store.db):
        try:
            result = answer(request.question, store)
        except ValueError as error:  # the caller's mistake: blank or too long
            raise HTTPException(422, str(error))
        except (OpenAIError, RuntimeError):  # not the caller's fault, and may work later
            # Keep the details out of the reply: they could reveal our setup.
            raise HTTPException(503, "The model is unavailable. Please try again.")
    return Reply(
        answer=result.text,
        sources=[
            Source(number=number, source=chunk.source, text=chunk.text)
            for number, chunk in result.sources.items()
        ],
    )
