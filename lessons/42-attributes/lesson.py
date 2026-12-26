"""Lesson 42: properties and attribute access. Run: uv run lesson.py"""


# Step 1: a value that is always right
class Layer:
    def __init__(self, inputs, outputs):
        self.inputs = inputs
        self.outputs = outputs

    @property
    def size(self):
        return self.inputs * self.outputs


layer = Layer(4, 3)
print(layer.size)
layer.outputs = 10
print(layer.size)
try:
    layer.size = 5
except AttributeError as error:
    print("AttributeError:", error)


# Step 2: check a value
class Trainer:
    def __init__(self, lr):
        self.lr = lr

    @property
    def lr(self):
        return self._lr

    @lr.setter
    def lr(self, value):
        if value <= 0:
            raise ValueError(f"lr must be positive, not {value}")
        self._lr = value


trainer = Trainer(0.1)
trainer.lr = 0.01
print(trainer.lr)
try:
    trainer.lr = -5
except ValueError as error:
    print("ValueError:", error)


# Step 3: first the object, then the class
class Model:
    kind = "text"


a = Model()
b = Model()
a.kind = "image"
print(a.kind, b.kind, Model.kind)
print(vars(a), vars(b))
del a.kind
print(a.kind)


# Step 4: when nothing is found
class Config:
    def __init__(self, values):
        self.values = values

    def __getattr__(self, name):
        if name in self.values:
            return self.values[name]
        raise AttributeError(f"no setting with the name {name}")


config = Config({"layers": 2, "lr": 0.1})
print(config.layers, config.values)
try:
    print(config.leyers)
except AttributeError as error:
    print("AttributeError:", error)


# Step 5: every change
class Watched:
    def __setattr__(self, name, value):
        print("set", name, "to", value)
        object.__setattr__(self, name, value)


watched = Watched()
watched.loss = 0.9
watched.loss = 0.5
print(watched.loss)
