"""Lesson 25: iterators and generators. Run: uv run lesson.py"""

from itertools import batched, islice

# Step 1: ask for the next value
words = iter(["the", "cat"])
print(next(words))
print(next(words))
# print(next(words))  # StopIteration

# Step 2: what a for loop does inside
words = iter(["the", "cat"])
while True:
    word = next(words, None)
    if word is None:
        break
    print(word)


# Step 3: yield gives one value, and waits
def countdown(n):
    while n > 0:
        yield n
        n -= 1


print(list(countdown(3)))


# Step 4: nothing happens before you ask
def load():
    print("load 1")
    yield 1
    print("load 2")
    yield 2


data = load()
print("ready")
print(next(data))
print(next(data))

numbers = countdown(3)
print(sum(numbers), sum(numbers))

# Step 5: one generator feeds the next
lines = ["The cat sat ", "", "The end "]
clean = (line.strip().lower() for line in lines)
full = (line for line in clean if line)
tokens = (word for line in full for word in line.split())
print(list(tokens))


# Step 6: endless, but only take what you need
def even_numbers():
    n = 0
    while True:
        yield n
        n += 2


print(list(islice(even_numbers(), 5)))
print(list(batched([1, 2, 3, 4, 5], 2)))
