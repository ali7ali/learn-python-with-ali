"""Lesson 24: recursion and trees. Run: uv run lesson.py"""


# Step 1: a function that calls itself, and knows when to stop
def countdown(n):
    if n == 0:
        print("Go!")
        return
    print(n)
    countdown(n - 1)


countdown(3)


# Step 2: solve a smaller problem first
def total(numbers):
    if not numbers:
        return 0
    return numbers[0] + total(numbers[1:])


print(total([2, 3, 4]))


# Step 4: lists inside lists
def flatten(value):
    if not isinstance(value, list):
        return [value]
    result = []
    for part in value:
        result += flatten(part)
    return result


print(flatten([1, [2, 3], [4, [5, [6]]]]))

# Step 5: walk through a tree
model = {
    "embedding": 50,
    "block": {"attention": 40, "mlp": 80},
    "head": 50,
}


def count(part):
    if not isinstance(part, dict):
        return part
    return sum(count(child) for child in part.values())


print(count(model), count(model["block"]))


def show(name, part, depth=0):
    print("    " * depth + f"{name}: {count(part)}")
    if isinstance(part, dict):
        for child_name, child in part.items():
            show(child_name, child, depth + 1)


show("model", model)
