"""Lesson 17: answers to the tasks. Try first."""

from collections import Counter, defaultdict

# Task 1: how many different words?
words = "the cat and the dog and the bird".split()
print(len(set(words)))

# Task 2: the two most common words
print(Counter(words).most_common(2))

# Task 3: group the words by their length
groups = defaultdict(list)
for word in ["cat", "bird", "dog", "fish"]:
    groups[len(word)].append(word)
print(dict(groups))

# Optional 4: remove duplicates, but keep the order
print(list(dict.fromkeys(words)))
