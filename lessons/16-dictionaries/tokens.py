"""Lesson 16: words become numbers, and numbers become words again."""

vocab = {"<unk>": 0, "the": 1, "cat": 2, "sat": 3}

ids = []
for word in "the dog sat".split():
    ids.append(vocab.get(word, vocab["<unk>"]))
print(ids)

words = {}
for word, number in vocab.items():
    words[number] = word
for number in ids:
    print(words[number])
