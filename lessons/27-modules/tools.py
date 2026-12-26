"""A module that you can import, and also run. Run: uv run tools.py"""

LIMIT = 100


def shorten(text, limit=LIMIT):
    """Cut a text, and add dots."""
    if len(text) <= limit:
        return text
    return text[:limit] + "..."


print("my name is", __name__)

if __name__ == "__main__":
    print(shorten("Attention is all you need", 9))
