"""In which order does autograd walk back? Run: uv run backward_order.py"""

# prediction = w * x + b        loss = (prediction - y) ** 2
made_from = {
    "loss": ["error"],
    "error": ["prediction", "y"],
    "prediction": ["product", "b"],
    "product": ["w", "x"],
    "w": [],
    "x": [],
    "b": [],
    "y": [],
}


def order(made_from, last):
    done = []

    def visit(value):
        if value in done:
            return
        for source in made_from[value]:
            visit(source)
        done.append(value)

    visit(last)
    return done


forward = order(made_from, "loss")
print("forward: ", " ".join(forward))
print("backward:", " ".join(reversed(forward)))
