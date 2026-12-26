# Lesson 71: tasks

The answers are in `answers.py`. Test them with `TestClient`, or with `/docs` in the browser.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `GET /species/Gentoo` gives a fact about this species. An unknown name gives 404. | `@app.get("/species/{name}")` and `raise HTTPException(status_code=404, detail=...)` | `{'name': 'Gentoo', 'fact': 'a flat bill'}` and `404` |
| 2. `POST /guess-many` takes a list of bills, and gives a list of names. | `bills: list[Bill]` | `['Adelie', 'Chinstrap']` |
| 3. `GET /names?limit=2` gives only two names. The limit must be from 1 to 3. | `limit: Annotated[int, Query(ge=1, le=3)] = 3` | `['Adelie', 'Chinstrap']`, and `422` for `limit=9` |

## Harder, optional

4. Start the service in one terminal, and run `ask.py` in a second one.
5. Protect `/guess` with a key: read the header `X-Key`, and answer 401 if it is wrong. Where does the right key come from? See lesson 66.
