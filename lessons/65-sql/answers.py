"""Lesson 65: answers to the tasks. Try first."""

from cafe import open_cafe

db = open_cafe()

# Task 1: all the orders from Dubai with coffee
print(db.execute("SELECT id FROM orders WHERE city = 'Dubai' AND drink = 'coffee'").fetchall())

# Task 2: which drinks did nobody order?
question = """
    SELECT d.drink
    FROM drinks AS d
    LEFT JOIN orders AS o ON o.drink = d.drink
    WHERE o.id IS NULL
"""
print(db.execute(question).fetchall())


# Task 3: a safe function
def cups_in(city: str, at_least: int) -> int:
    question = "SELECT SUM(cups) FROM orders WHERE city = ? AND cups >= ?"
    return db.execute(question, (city, at_least)).fetchone()[0]


print(cups_in("Dubai", 2))
db.close()
