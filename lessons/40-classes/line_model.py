"""Lesson 40: a model that learns a line. It is an object that holds its weights."""


class LineModel:
    def __init__(self):
        self.weight = 0.0
        self.bias = 0.0

    def predict(self, x):
        return self.weight * x + self.bias

    def train(self, points, lr=0.05):
        for x, y in points:
            error = self.predict(x) - y
            self.weight -= lr * error * x
            self.bias -= lr * error


points = [(0, 1), (1, 3), (2, 5), (3, 7)]  # y = 2x + 1
model = LineModel()
print(vars(model))
for _ in range(200):
    model.train(points)
print(f"{model.weight:.2f} {model.bias:.2f}")
print(f"{model.predict(10):.2f}")
