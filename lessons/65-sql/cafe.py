"""Builds the database of our cafe in out/cafe.db."""

import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"

TABLES = """
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS drinks;
CREATE TABLE drinks (drink TEXT PRIMARY KEY, price REAL NOT NULL);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    day TEXT NOT NULL,
    city TEXT NOT NULL,
    drink TEXT NOT NULL,
    cups INTEGER NOT NULL
);
"""


def read(name: str) -> list[tuple]:
    with (HERE / "data" / name).open(encoding="utf-8", newline="") as file:
        rows = csv.reader(file)
        next(rows)  # the names of the columns
        return [tuple(row) for row in rows]


def open_cafe() -> sqlite3.Connection:
    """A fresh database with 8 orders and 4 drinks."""
    OUT.mkdir(exist_ok=True)
    connection = sqlite3.connect(OUT / "cafe.db")
    connection.executescript(TABLES)
    with connection:
        connection.executemany("INSERT INTO drinks VALUES (?, ?)", read("drinks.csv"))
        connection.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", read("orders.csv"))
    return connection
