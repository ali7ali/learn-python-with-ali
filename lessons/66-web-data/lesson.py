"""Lesson 66: data from the web. Run: uv run lesson.py"""

import requests
from fetch import fetch
from practice_server import start

server = start()  # our own small server, so that nobody is disturbed

# Step 1: one request
response = requests.get(f"{server}/books", timeout=10)
print(response.status_code, response.ok)
data = response.json()
print(data["books"][0], len(data["books"]))

# Step 2: values in the address
response = requests.get(f"{server}/books", params={"page": 3}, timeout=10)
print(response.url.split("/")[-1])
print(len(response.json()["books"]))

# Step 3: errors
response = requests.get(f"{server}/films", timeout=10)
print(response.status_code)
try:
    response.raise_for_status()
except requests.HTTPError as error:
    print(type(error).__name__, str(error)[:30])

# Step 4: try again, but slowly
print(fetch(f"{server}/shaky"))
print(fetch(f"{server}/busy"))

# Step 5: all the pages
books, page = [], 1
while page is not None:
    data = fetch(f"{server}/books", params={"page": page})
    books.extend(data["books"])
    page = data["next_page"]
print(len(books), books[-1])
