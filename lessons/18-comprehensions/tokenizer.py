"""Lesson 18: a complete tokenizer that works with single characters."""

text = "hello world"

chars = sorted(set(text))
to_id = {char: i for i, char in enumerate(chars)}
to_char = {i: char for char, i in to_id.items()}

ids = [to_id[char] for char in "hello"]
print(ids)
print("".join([to_char[i] for i in ids]))
