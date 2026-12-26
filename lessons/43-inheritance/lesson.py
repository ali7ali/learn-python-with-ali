"""Lesson 43: inheritance and composition. Run: uv run lesson.py"""

from abc import ABC, abstractmethod


# Step 1 and 2: a parent, and super(). forgot.py shows what happens without super()
class Model:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"I am {self.name}"

    def predict(self, x):
        return x


class LineModel(Model):
    def __init__(self, name, weight):
        super().__init__(name)
        self.weight = weight

    # Step 3: the child has its own version
    def predict(self, x):
        return self.weight * x


print(Model("same").describe())
print(LineModel("line", 3).describe())

for model in [Model("same"), LineModel("line", 3)]:
    print(model.name, model.predict(2))


# Step 4: rules for every child
class Tokenizer(ABC):
    @abstractmethod
    def encode(self, text): ...

    def count(self, text):
        return len(self.encode(text))


class ByteTokenizer(Tokenizer):
    def encode(self, text):
        return list(text.encode("utf-8"))


class Unfinished(Tokenizer):
    pass


print(ByteTokenizer().count("café"))
try:
    Unfinished()
except TypeError as error:
    print("TypeError:", error)

# Step 5: who is asked first?
print([cls.__name__ for cls in LineModel.__mro__])
print(isinstance(LineModel("line", 3), Model), issubclass(Model, LineModel))


# Step 6: is a, or has a?
class Trainer:
    def __init__(self, model):
        self.model = model

    def report(self):
        return f"training {self.model.name}"


print(Trainer(LineModel("line", 3)).report())
