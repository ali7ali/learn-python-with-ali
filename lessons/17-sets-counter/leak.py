"""Lesson 17: a model with 100 percent. Did it cheat?"""

train = ["what is a list?", "what is a loop?", "what is a set?", "what is a bug?"]
test = ["what is a loop?", "what is a set?"]

seen = set(train) & set(test)
print(f"{len(seen)} of {len(test)} test questions were in the training data")
