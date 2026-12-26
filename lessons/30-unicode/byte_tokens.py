"""The simplest tokenizer: bytes. Run: uv run byte_tokens.py"""


def encode(text):
    """Turn a text into numbers from 0 to 255."""
    return list(text.encode("utf-8"))


def decode(ids):
    """Turn the numbers back into a text."""
    return bytes(ids).decode("utf-8", errors="replace")


print(encode("Hi 🤖"))
print(decode(encode("Hi 🤖")))
for text in ["hello", "مرحبا", "你好"]:
    print(text, len(text), "characters", len(encode(text)), "tokens")
