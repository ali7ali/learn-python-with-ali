"""A shape test, before the long run. Run: uv run shapes.py"""


def shape(table):
    """Return the number of rows and columns."""
    return len(table), len(table[0])


def multiply(a, b):
    """Multiply two tables (matrices)."""
    assert shape(a)[1] == shape(b)[0], f"shapes don't fit: {shape(a)} and {shape(b)}"
    columns = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, column)) for column in columns] for row in a]


batch = [[1, 2, 3], [4, 5, 6]]  # 2 examples with 3 numbers
weights = [[1, 0], [0, 1], [1, 1]]  # from 3 numbers to 2
result = multiply(batch, weights)
print(shape(result), result)
assert shape(result) == (2, 2)
