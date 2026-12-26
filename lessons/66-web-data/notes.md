## 1. The question

The data that you need is on another computer. How do you ask for it? And what does your program do when the server says: not now?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Ask | One request, one answer |
| 2. Params | Say what you want |
| 3. Errors | The first digit |
| 4. Retry | Wait, and ask again |
| 5. Pages | Page after page |
| 6. Polite | Be a good guest |

## 3. One request

```python
import requests

response = requests.get("https://pypi.org/pypi/numpy/json", timeout=10)
response.raise_for_status()
data = response.json()
print(data["info"]["version"])
```

Always give a `timeout`. Without it, `requests` can wait forever.

| Status | Meaning |
| --- | --- |
| 200 | It worked |
| 401 | The key is wrong or missing |
| 404 | Not found |
| 429 | You ask too often |
| 503 | The server can't answer now |

2.. is good, 4.. is your mistake, 5.. is the server's problem.

## 4. Try again, but slowly

`fetch.py` has one careful function for all requests. It tries again only for 429, 500, 502, 503 and 504. It waits twice as long each time, and it listens to the header `Retry-After`.

## 5. Page after page

```python
books, page = [], 1
while page is not None:
    data = fetch(f"{server}/books", params={"page": page})
    books.extend(data["books"])
    page = data["next_page"]
```

Every API does this in its own way. Read the documentation first.

## 6. Be a good guest

- Is there an API? Use it, not the web page.
- Read the terms and `robots.txt`.
- Ask slowly, and save the answer.
- Be careful with data about people.
- Look for the licence. "I can download it" doesn't mean "I may use it".

**In AI:** you ask a language model with `requests.post`, a list of messages, and a key. The key comes from the environment, never from the code. Our practice model knows the key `my-secret-key`:

```console
PRACTICE_KEY=my-secret-key uv run ask_model.py
```

In PowerShell, write `$env:PRACTICE_KEY = "my-secret-key"` first, and then `uv run ask_model.py`.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| No timeout | `timeout=10` |
| `response.json()` without a check | First `response.raise_for_status()` |
| The key is in the code | `os.environ["MY_KEY"]` |
| Ask again at once, forever | Wait longer each time, and stop after some tries |

## 8. Your turn

1. Get the titles of page 2.
2. Write a generator for all the books.
3. Write a function that never asks twice.

## 9. Check yourself

1. Does `requests.get` stop with an error for a 404?
2. For which of these is a second try a good idea: 401, 404, 503?
3. Your key was on GitHub for one minute. What do you do?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. No. Only `raise_for_status` does. 2. 503. 3. Delete the key at the service, and make a new one. It's not enough to delete it on GitHub.

## Read more

- [Requests: quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [HTTP status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)
