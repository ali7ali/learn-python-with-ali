"""Clean a text."""


def clean(text):
    """Return the text in small letters, without full stops."""
    return text.lower().replace(".", "")
