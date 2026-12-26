def guess(length: float, depth: float) -> str:
    """Two borders, found by eye. Both sizes are in mm."""
    if length <= 0 or depth <= 0:
        raise ValueError("length and depth must be larger than 0")
    if length < 43:
        return "Adelie"
    if depth < 17:
        return "Gentoo"
    return "Chinstrap"
