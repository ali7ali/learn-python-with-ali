"""Lesson 41: special methods. Run: uv run lesson.py"""


class Plain:
    def __init__(self, values):
        self.values = values


print(str(Plain([1, 2]))[:26])


class Vector:
    def __init__(self, values):
        self.values = list(values)

    # Step 1
    def __repr__(self):
        return f"Vector({self.values})"

    # Step 2
    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        pairs = zip(self.values, other.values, strict=True)
        return Vector(a + b for a, b in pairs)

    # Step 3
    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.values == other.values

    __hash__ = None  # a vector can change, so it can't be a key

    # Step 4
    def __len__(self):
        return len(self.values)

    def __getitem__(self, index):
        return self.values[index]


a = Vector([1, 2, 3])
b = Vector([10, 20, 30])
print(a, [a, b])
print(a + b)
try:
    a + 5
except TypeError as error:
    print("TypeError:", error)
print(Vector([1, 2]) == Vector([1, 2]), Vector([1, 2]) == "text")
print(len(a), a[0], a[-1], a[1:])

# Step 5: loops for free
print([number * 2 for number in a], 2 in a, sum(a), max(a))


# Step 6: an object that you can call
class Scale:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, vector):
        return Vector(self.factor * value for value in vector)


double = Scale(2)
print(double(a))
print(double(a) == double.__call__(a))
