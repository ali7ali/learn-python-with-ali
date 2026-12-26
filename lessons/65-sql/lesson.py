"""Lesson 65: SQL for Python users. Run: uv run lesson.py"""

import sqlite3

import pandas as pd
from cafe import open_cafe

db = open_cafe()


def ask(question: str, values: tuple = ()) -> None:
    for row in db.execute(question, values):
        print(row)


# Step 1: which columns, from which table?
ask("SELECT drink, cups FROM orders LIMIT 3")

# Step 2: filter and sort
ask("SELECT id, city, cups FROM orders WHERE cups >= 2 ORDER BY cups DESC")

# Step 3: groups
ask("""
    SELECT city, COUNT(*), SUM(cups)
    FROM orders
    GROUP BY city
    HAVING SUM(cups) > 2
""")

# Step 4: join two tables
ask("""
    SELECT o.city, SUM(o.cups * d.price) AS total
    FROM orders AS o
    JOIN drinks AS d ON d.drink = o.drink
    GROUP BY o.city
    ORDER BY total DESC
""")

# Step 5: values from outside always go in with a question mark
city = "Cairo"
ask("SELECT id, drink FROM orders WHERE city = ?", (city,))

# Step 6: write, all or nothing
with db:
    db.execute("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", (9, "2026-10-06", "Cairo", "tea", 1))
try:
    with db:
        db.execute("UPDATE drinks SET price = 0")
        db.execute("INSERT INTO orders VALUES (9, '2026-10-06', 'Cairo', 'tea', 1)")
except sqlite3.IntegrityError as error:
    print(error)
ask("SELECT COUNT(*) FROM orders")
ask("SELECT price FROM drinks WHERE drink = 'tea'")

# From SQL to pandas
print(pd.read_sql("SELECT drink, SUM(cups) AS cups FROM orders GROUP BY drink", db))
db.close()
