"""Load a large model once, not for every request. Run: uv run model_app.py"""

import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


class SlowModel:
    """A toy. A real model needs seconds or minutes to load."""

    def __init__(self) -> None:
        print("loading the model")
        time.sleep(0.5)

    def answer(self, text: str) -> str:
        return text.upper()


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = SlowModel()  # before the first request
    yield
    print("cleaning up")  # after the last request


app = FastAPI(lifespan=lifespan)


class Question(BaseModel):
    texts: list[str] = Field(min_length=1, max_length=8)


@app.post("/answer")
def answer(question: Question, request: Request) -> list[str]:
    return [request.app.state.model.answer(text) for text in question.texts]


if __name__ == "__main__":
    with TestClient(app) as client:
        for texts in [["hello"], ["one", "two"], []]:
            response = client.post("/answer", json={"texts": texts})
            print(response.status_code, response.json() if response.is_success else "refused")
