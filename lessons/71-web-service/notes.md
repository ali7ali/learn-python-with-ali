## 1. The idea

A web service waits for questions, calls your function, and sends the answer back.

```console
$ uv add "fastapi[standard]"
$ uv run fastapi dev app.py
```

| Address | What you find |
| --- | --- |
| `http://127.0.0.1:8000/health` | the first address |
| `http://127.0.0.1:8000/docs` | the documentation, with "Try it out" |

`127.0.0.1` is always your own computer. `8000` is the port. Stop it with Ctrl + C.

## 2. A function gets an address

```python
app = FastAPI(title="Penguin service")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
```

## 3. Data comes in

```python
class Bill(BaseModel):
    length: float = Field(gt=0, lt=100)
    depth: float = Field(gt=0, lt=50)


@app.post("/guess")
def guess_species(bill: Bill) -> Answer:
    return Answer(species=guess(bill.length, bill.depth))
```

FastAPI reads the type hint, checks the JSON, and gives you a finished object.

## 4. Status codes

| Code | Meaning |
| --- | --- |
| 200 | everything is fine |
| 404 | this address does not exist |
| 405 | the address exists, but not for GET (or POST) |
| 422 | the data is wrong. The answer explains why |

## 5. Test it without a network

```python
client = TestClient(app)
response = client.post("/guess", json={"length": 38, "depth": 18})
assert response.json() == {"species": "Adelie"}
```

`TestClient` needs one more package: `uv add --dev httpx2`. Older texts say `httpx`. That still works, but you see a warning.

## 6. In AI: load the model once

Load a large model in `lifespan`, before `yield`. Then it is ready for every request. See `model_app.py`.

Write `def` for slow work, not `async def`. FastAPI runs normal functions in threads, so other requests don't have to wait.
