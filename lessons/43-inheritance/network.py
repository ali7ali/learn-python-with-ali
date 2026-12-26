"""Lesson 43: a small network in the style of PyTorch, with plain Python."""


class Module:
    def __call__(self, x):
        return self.forward(x)

    def forward(self, x):
        raise NotImplementedError("write forward in your own class")


class Linear(Module):
    def __init__(self, weight, bias):
        super().__init__()
        self.weight = weight
        self.bias = bias

    def forward(self, x):
        return self.weight * x + self.bias


class ReLU(Module):
    def forward(self, x):
        return max(0, x)


class Network(Module):
    def __init__(self):
        super().__init__()
        self.layers = [Linear(2, -6), ReLU(), Linear(10, 1)]

    def forward(self, x):
        for layer in self.layers:
            x = layer(x)
        return x


model = Network()
print(model(5), model(1))
