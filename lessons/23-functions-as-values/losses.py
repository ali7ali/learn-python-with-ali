"""Two models, two losses, two winners. Run: uv run losses.py"""


def absolute(error):
    """The size of the error."""
    return abs(error)


def squared(error):
    """The error times itself: large errors count much more."""
    return error**2


def mean_loss(errors, loss):
    """Return the average loss. The loss is a function."""
    return sum(loss(error) for error in errors) / len(errors)


model_a = [1, -1, 1, -1]  # always a little wrong
model_b = [0, 0, 0, 3]  # three times perfect, once far away

for loss in [absolute, squared]:
    print(loss.__name__, mean_loss(model_a, loss), mean_loss(model_b, loss))
