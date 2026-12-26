"""Lesson 66: answers to the tasks. Try first."""

from fetch import fetch
from practice_server import start

server = start()

# Task 1: the titles of page 2
data = fetch(f"{server}/books", params={"page": 2})
print([book["title"] for book in data["books"]][:3])


# Task 2: a generator that gives one book after the other
def all_books():
    page = 1
    while page is not None:
        data = fetch(f"{server}/books", params={"page": page})
        yield from data["books"]
        page = data["next_page"]


print(sum(1 for book in all_books()))

# Task 3: save what you have, and don't ask twice
saved = {}


def fetch_once(url: str) -> dict:
    if url not in saved:
        print("asking the server")
        saved[url] = fetch(url)
    return saved[url]


fetch_once(f"{server}/books")
fetch_once(f"{server}/books")
print(len(saved))
