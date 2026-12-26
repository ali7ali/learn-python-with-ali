"""Stream text in batches of tokens. Run: uv run stream.py"""


def read_texts():
    """Pretend that these texts come from a huge file."""
    for text in ["the cat sat", "on the mat", "the end"]:
        print("read:", text)
        yield text


def tokens(texts):
    """Give back one word after the other."""
    for text in texts:
        yield from text.split()


def batches(items, size):
    """Collect items into lists of the same size."""
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


for batch in batches(tokens(read_texts()), 4):
    print(batch)
