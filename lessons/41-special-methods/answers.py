"""Lesson 41: answers to the tasks. Try first."""


# Task 1: a clear repr
class Model:
    def __init__(self, weight, bias):
        self.weight = weight
        self.bias = bias

    def __repr__(self):
        return f"Model(weight={self.weight}, bias={self.bias})"


print(Model(2, 1))


# Task 2: a vector times a number, from both sides
class Vector:
    def __init__(self, values):
        self.values = list(values)

    def __repr__(self):
        return f"Vector({self.values})"

    def __mul__(self, number):
        return Vector(number * value for value in self.values)

    def __rmul__(self, number):
        return self * number


print(Vector([1, 2]) * 3, 3 * Vector([1, 2]))


# Task 3: many steps, one call
class Pipeline:
    def __init__(self, steps):
        self.steps = steps

    def __call__(self, value):
        for step in self.steps:
            value = step(value)
        return value


clean = Pipeline([str.strip, str.lower, str.split])
print(clean("  Hello AI World "))
