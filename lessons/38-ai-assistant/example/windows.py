"""The first version, as an assistant could write it. It has a bug."""


def windows(tokens, size, step):
    """Cut tokens into windows of the same size. The last one may be shorter."""
    result = []
    for start in range(0, len(tokens) - size + 1, step):
        result.append(tokens[start : start + size])
    return result
