"""Two layers of a very small network, as functions. Run: uv run network.py"""


def layer(x, weight, bias):
    """Multiply by a weight and add a bias."""
    return x * weight + bias


def relu(x):
    """Keep positive numbers, and turn negative ones into 0."""
    return max(0, x)


def network(x):
    """Send one number through two layers."""
    x = relu(layer(x, 2, 1))
    return layer(x, 3, -4)


print(network(5))
print(network(-3))
