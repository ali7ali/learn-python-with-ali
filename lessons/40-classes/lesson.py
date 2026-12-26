"""Lesson 40: classes and objects. Run: uv run lesson.py"""


# Step 1 to 3: data and functions together
class Model:
    def __init__(self, weight, bias):
        self.weight = weight
        self.bias = bias

    def predict(self, x):
        return self.weight * x + self.bias

    def move(self, step):
        self.weight += step


first = Model(2, 1)
second = Model(5, 0)
print(first.weight, second.weight)
print(first.predict(10), second.predict(10))
print(Model.predict(first, 10))

first.move(3)
print(first.weight, second.weight)

# Step 4: two names for one object
copy = first
copy.weight = 100
print(first.weight)
print(copy is first, Model(1, 1) == Model(1, 1))

# Step 6: look inside
print(vars(second))
print(type(second).__name__, isinstance(second, Model))
print(hasattr(second, "weight"), hasattr(second, "wieght"))
