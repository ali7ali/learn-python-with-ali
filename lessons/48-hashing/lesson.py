"""Lesson 48: hashing, and results that are saved. Run: uv run lesson.py"""

from functools import lru_cache


# Step 1: a very small hash function
def small_hash(key, size=8):
    return sum(ord(letter) for letter in key) % size


for word in ["cat", "dog", "bird", "act"]:
    print(word, small_hash(word))


# Step 2 and 3: our own dictionary
class SmallDict:
    def __init__(self, size=8):
        self.boxes = [[] for _ in range(size)]

    def __setitem__(self, key, value):
        box = self.boxes[small_hash(key, len(self.boxes))]
        for i, (old_key, _) in enumerate(box):
            if old_key == key:
                box[i] = (key, value)
                return
        box.append((key, value))

    def __getitem__(self, key):
        box = self.boxes[small_hash(key, len(self.boxes))]
        for old_key, value in box:
            if old_key == key:
                return value
        raise KeyError(key)


ids = SmallDict()
for i, word in enumerate(["cat", "dog", "bird", "act"]):
    ids[word] = i
print(ids.boxes)
print(ids["act"])

# Step 4: which keys are allowed?
places = {(2, 3): "door"}
print(places[(2, 3)])
try:
    places[[2, 3]] = "window"
except TypeError as error:
    print("TypeError:", error)


# Step 5: save results with lru_cache
@lru_cache(maxsize=1000)
def slow_square(n):
    print("calculate", n)
    return n * n


print(slow_square(4), slow_square(4), slow_square(5), slow_square(4))
print(slow_square.cache_info())


# Step 6: the fewest coins
def greedy(coins, amount):
    count = 0
    for coin in sorted(coins, reverse=True):
        count += amount // coin
        amount = amount % coin
    return count


def fewest_coins(coins, amount):
    best = [0]
    for a in range(1, amount + 1):
        best.append(1 + min(best[a - coin] for coin in coins if coin <= a))
    return best


print(greedy([1, 3, 4], 6))
print(fewest_coins([1, 3, 4], 6))
