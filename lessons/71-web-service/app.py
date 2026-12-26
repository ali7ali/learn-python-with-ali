"""A small web service. Run: uv run fastapi dev app.py"""

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Penguin service")


class Bill(BaseModel):
    length: float = Field(gt=0, lt=100, description="in mm")
    depth: float = Field(gt=0, lt=50, description="in mm")


class Answer(BaseModel):
    species: str


def guess(length: float, depth: float) -> str:
    """The rule from lesson 67."""
    if length < 43:
        return "Adelie"
    if depth < 17:
        return "Gentoo"
    return "Chinstrap"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/guess")
def guess_species(bill: Bill) -> Answer:
    return Answer(species=guess(bill.length, bill.depth))
