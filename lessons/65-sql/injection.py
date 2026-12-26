"""Why an f-string is dangerous in SQL. Run: uv run injection.py"""

from cafe import open_cafe

db = open_cafe()
city = "x' OR '1' = '1"  # somebody typed this into a search box

bad = db.execute(f"SELECT id FROM orders WHERE city = '{city}'").fetchall()
print(len(bad), "orders")

good = db.execute("SELECT id FROM orders WHERE city = ?", (city,)).fetchall()
print(len(good), "orders")
db.close()
