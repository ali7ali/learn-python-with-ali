"""Lesson 21: answers to the tasks. Try first."""


# Task 1: a function with default values
def make_prompt(question, language="English", words=50):
    """Build a prompt for a language model."""
    return f"{question} Answer in {language}, with at most {words} words."


print(make_prompt("What is a list?"))
print(make_prompt("What is a list?", words=20))


# Task 2: how far apart are the values?
def spread(*numbers):
    """Return the difference between the largest and the smallest number."""
    return max(numbers) - min(numbers)


print(spread(3, 9, 4))


# Task 3: repair the trap
def add_word(word, words=None):
    """Add a word to a list, or start a new list."""
    if words is None:
        words = []
    words.append(word)
    return words


print(add_word("cat"), add_word("dog"))
