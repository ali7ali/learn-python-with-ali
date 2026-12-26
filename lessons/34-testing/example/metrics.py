"""Small functions that we want to test."""

import math


def accuracy(predictions, targets):
    """Return the share of correct predictions."""
    if len(predictions) != len(targets):
        raise ValueError("the two lists must have the same length")
    if not targets:
        return 0.0
    pairs = zip(predictions, targets)
    return sum(a == b for a, b in pairs) / len(targets)


def softmax(scores):
    """Turn scores into chances that add up to 1."""
    top = max(scores)
    powers = [math.exp(score - top) for score in scores]
    return [power / sum(powers) for power in powers]
