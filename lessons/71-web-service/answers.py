"""Lesson 71: answers to the tasks. Try first."""

from typing import Annotated

from app import Bill, guess
from fastapi import FastAPI, HTTPException, Query
from fastapi.testclient import TestClient

app = FastAPI()
FACTS = {"Adelie": "a short bill", "Gentoo": "a flat bill", "Chinstrap": "a long, deep bill"}


# Task 1: a value in the path, and a 404 if we don't know it
@app.get("/species/{name}")
def species(name: str) -> dict[str, str]:
    if name not in FACTS:
        raise HTTPException(status_code=404, detail=f"I don't know {name}")
    return {"name": name, "fact": FACTS[name]}


# Task 2: many penguins in one request
@app.post("/guess-many")
def guess_many(bills: list[Bill]) -> list[str]:
    return [guess(bill.length, bill.depth) for bill in bills]


# Task 3: a value after the question mark, with a limit
@app.get("/names")
def names(limit: Annotated[int, Query(ge=1, le=3)] = 3) -> list[str]:
    return sorted(FACTS)[:limit]


client = TestClient(app)
print(client.get("/species/Gentoo").json())
print(client.get("/species/Eagle").status_code, client.get("/species/Eagle").json())
many = [{"length": 38, "depth": 18}, {"length": 50, "depth": 19}]
print(client.post("/guess-many", json=many).json())
print(client.get("/names?limit=2").json(), client.get("/names?limit=9").status_code)
