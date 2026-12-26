"""Lesson 42, step 6: an object that notices its parameters. nn.Module has the same idea."""


class Parameter:
    def __init__(self, value):
        self.value = value


class Module:
    def __init__(self):
        object.__setattr__(self, "found", {})

    def __setattr__(self, name, value):
        if isinstance(value, Parameter):
            self.found[name] = value
        object.__setattr__(self, name, value)


model = Module()
model.weight = Parameter(2.0)
model.bias = Parameter(1.0)
model.name = "tiny"
model.extra = [Parameter(3.0)]
print(list(model.found))
