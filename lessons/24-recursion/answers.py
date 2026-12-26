"""Lesson 24: answers to the tasks. Try first."""


# Task 1: the factorial, 5 * 4 * 3 * 2 * 1
def factorial(n):
    """Return n * (n - 1) * ... * 1."""
    if n == 0:
        return 1
    return n * factorial(n - 1)


print(factorial(5))


# Task 2: how deep is a nested list?
def depth(value):
    """Return 0 for a number, 1 for a flat list, and so on."""
    if not isinstance(value, list):
        return 0
    return 1 + max([depth(part) for part in value], default=0)


print(depth(7), depth([1, 2]), depth([1, [2, [3]]]))


# Task 3: all names in a folder tree
folders = {"src": {"model.py": None, "data": {"load.py": None}}, "README.md": None}


def files(tree):
    """Return the names of all files. A file has the value None."""
    names = []
    for name, child in tree.items():
        if child is None:
            names.append(name)
        else:
            names += files(child)
    return names


print(files(folders))
