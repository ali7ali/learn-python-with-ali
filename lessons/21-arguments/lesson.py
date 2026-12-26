"""Lesson 21: arguments. Run: uv run lesson.py"""


# Step 1 and 2: names and default values
def train(epochs, lr=0.01, batch_size=32):
    """Pretend to train, and say what we would do."""
    return f"{epochs} epochs, lr {lr}, batches of {batch_size}"


print(train(10, 0.1, 64))
print(train(epochs=10, lr=0.1, batch_size=64))
print(train(10))
print(train(10, batch_size=64))


# Step 3: the trap. A default value is made only once
def add_loss(loss, history=[]):  # noqa: B006
    history.append(loss)
    return history


print(add_loss(0.9))
print(add_loss(0.5))


def add_loss_fixed(loss, history=None):
    if history is None:
        history = []
    history.append(loss)
    return history


print(add_loss_fixed(0.9))
print(add_loss_fixed(0.5))


# Step 4: as many values as you like
def average(*numbers):
    return sum(numbers) / len(numbers)


print(average(1, 2, 6))
print(average(4, 8))


# Step 5: as many named values as you like
def log(step, **values):
    print(step, values)


log(1, loss=0.9, lr=0.01)
log(2, loss=0.7, note="better")

# Step 6: the other way round, when you call
config = {"lr": 0.1, "batch_size": 64}
print(train(5, **config))
scores = [1, 2, 6]
print(average(*scores))
