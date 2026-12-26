"""Questions about a chat model, answered with SQL. Run: uv run chats.py"""

import sqlite3

db = sqlite3.connect(":memory:")  # a database that lives only in the memory
db.execute("CREATE TABLE chats (id INTEGER PRIMARY KEY, model TEXT, tokens INTEGER, liked INTEGER)")
rows = [
    ("v1", 120, 1),
    ("v1", 300, 0),
    ("v1", 210, 0),
    ("v1", 90, 1),
    ("v2", 80, 1),
    ("v2", 150, 1),
    ("v2", 100, 0),
    ("v2", 110, 1),
]
with db:
    db.executemany("INSERT INTO chats (model, tokens, liked) VALUES (?, ?, ?)", rows)

question = """
    SELECT model, COUNT(*), AVG(tokens), AVG(liked)
    FROM chats
    GROUP BY model
"""
for row in db.execute(question):
    print(row)
db.close()
