"""A formula as a tree. Run: uv run graph.py"""


def evaluate(node):
    """Return the value of a number, or of (sign, left, right)."""
    if not isinstance(node, tuple):
        return node
    sign, left, right = node
    a = evaluate(left)
    b = evaluate(right)
    return a + b if sign == "+" else a * b


formula = ("+", ("*", 3, 4), 2)
print(evaluate(formula))
