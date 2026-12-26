"""Code that looks right, and is wrong. Run: uv run unique.py"""


def unique_wrong(lines):
    """Remove duplicates, but the order gets lost."""
    return list(set(lines))


def unique(lines):
    """Remove duplicates, and keep the first one of each."""
    return list(dict.fromkeys(lines))


lines = ["b", "a", "b", "c", "a"]
print(unique(lines))
print(sorted(unique_wrong(lines)) == sorted(unique(lines)), "but the order is luck")
