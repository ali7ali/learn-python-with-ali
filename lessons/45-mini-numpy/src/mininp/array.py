"""One class: a table of numbers with a shape."""

import math


def shape_of(values) -> tuple[int, ...]:
    """Find the shape of nested lists: [[1, 2, 3], [4, 5, 6]] has the shape (2, 3)."""
    if not isinstance(values, list):
        return ()
    if not values:
        return (0,)
    shapes = [shape_of(value) for value in values]
    for row, shape in enumerate(shapes):
        if shape != shapes[0]:
            raise ValueError(f"row {row} has the shape {shape}, but row 0 has {shapes[0]}")
    return (len(values), *shapes[0])


def flatten(values) -> list:
    """Put all the numbers of nested lists into one flat list."""
    if not isinstance(values, list):
        return [values]
    return [number for value in values for number in flatten(value)]


class Array:
    """Holds one flat list of numbers, and the shape that tells how to read it."""

    def __init__(self, values):
        self.shape = shape_of(values)
        self.data = flatten(values)

    @classmethod
    def from_flat(cls, data, shape):
        """Build an array from a flat list. All other methods use this."""
        array = cls([])
        array.data = list(data)
        array.shape = shape
        if len(array.data) != math.prod(shape):
            raise ValueError(f"{len(array.data)} numbers don't fit into the shape {shape}")
        return array

    def tolist(self):
        """Turn the array back into nested lists."""
        if not self.shape:
            return self.data[0]
        if len(self.shape) == 1:
            return list(self.data)
        return [self[row].tolist() for row in range(self.shape[0])]

    def __repr__(self):
        return f"Array({self.tolist()})"

    def __len__(self):
        return self.shape[0]

    def __eq__(self, other):
        if not isinstance(other, Array):
            return NotImplemented
        return self.shape == other.shape and self.data == other.data

    __hash__ = None

    def __getitem__(self, index):
        """a[1] gives a row, a[1, 2] gives a number."""
        if not isinstance(index, tuple):
            index = (index,)
        if len(index) > len(self.shape):
            raise IndexError(f"{len(index)} indexes for the shape {self.shape}")
        start, step = 0, len(self.data)
        for position, size in zip(index, self.shape, strict=False):
            if not -size <= position < size:
                raise IndexError(f"index {position} is outside, the size is {size}")
            step //= size
            start += position % size * step
        rest = self.shape[len(index) :]
        part = self.data[start : start + step]
        return Array.from_flat(part, rest) if rest else part[0]

    def combine(self, other, function):
        """Use a function on every pair of numbers, or on every number and one other number."""
        if isinstance(other, int | float):
            return Array.from_flat([function(a, other) for a in self.data], self.shape)
        if not isinstance(other, Array):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError(f"shapes {self.shape} and {other.shape} don't match")
        pairs = zip(self.data, other.data, strict=True)
        return Array.from_flat([function(a, b) for a, b in pairs], self.shape)

    def __add__(self, other):
        return self.combine(other, lambda a, b: a + b)

    def __mul__(self, other):
        return self.combine(other, lambda a, b: a * b)

    __radd__ = __add__
    __rmul__ = __mul__

    @property
    def T(self):
        """The transposed table: rows become columns."""
        rows, columns = self.shape
        data = [
            self.data[row * columns + column] for column in range(columns) for row in range(rows)
        ]
        return Array.from_flat(data, (columns, rows))

    def __matmul__(self, other):
        """Multiply two tables: every row with every column."""
        if not isinstance(other, Array):
            return NotImplemented
        if len(self.shape) != 2 or len(other.shape) != 2:
            raise ValueError(f"@ needs two tables, not {self.shape} and {other.shape}")
        if self.shape[1] != other.shape[0]:
            raise ValueError(
                f"{self.shape} @ {other.shape}: {self.shape[1]} columns need "
                f"{self.shape[1]} rows, not {other.shape[0]}"
            )
        columns = other.T
        data = [
            sum(a * b for a, b in zip(row.data, column.data, strict=True))
            for row in self
            for column in columns
        ]
        return Array.from_flat(data, (self.shape[0], other.shape[1]))

    def isclose(self, other, tolerance=1e-9):
        """True if all the numbers are almost equal."""
        return self.shape == other.shape and all(
            math.isclose(a, b, abs_tol=tolerance)
            for a, b in zip(self.data, other.data, strict=True)
        )
