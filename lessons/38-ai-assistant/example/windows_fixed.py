"""The second version, after the tests found the bug."""


def windows(tokens, size, step):
    """Cut tokens into windows of the same size. The last one may be shorter."""
    if size < 1 or step < 1:
        raise ValueError("size and step must be at least 1")
    starts = range(0, len(tokens), step)
    return [tokens[start : start + size] for start in starts]
