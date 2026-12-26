"""Lesson 16: dictionaries. Run: uv run lesson.py"""

# Step 1: look up a value by its key
vocab = {"the": 0, "cat": 1, "sat": 2}
print(vocab["cat"])
print(len(vocab))

# Step 2: when the key is missing
print("dog" in vocab)
print(vocab.get("dog"))
print(vocab.get("dog", -1))

# Step 3: add, change and remove
vocab["dog"] = 3
vocab["the"] = 10
number = vocab.pop("sat")
print(vocab, number)

# Step 4: loop over the pairs
prices = {"small": 2, "large": 8}
for name, price in prices.items():
    print(name, price)

# Step 5: a dictionary inside a dictionary
config = {
    "model": "tiny",
    "training": {"epochs": 3, "lr": 0.001},
}
print(config["training"]["lr"])
config["training"]["epochs"] = 5
print(config)

# Step 6: build a vocabulary from a text
text = "the cat sat on the mat"
vocab = {}
for word in text.split():
    if word not in vocab:
        vocab[word] = len(vocab)
print(vocab)
