"""Lesson 20: answers to the tasks. Try first."""


# Task 1: from Celsius to Fahrenheit
def to_fahrenheit(celsius):
    """Turn degrees Celsius into degrees Fahrenheit."""
    return celsius * 9 / 5 + 32


print(to_fahrenheit(100), to_fahrenheit(20))


# Task 2: how many answers are correct?
def accuracy(predictions, targets):
    """Return the share of predictions that are correct."""
    correct = 0
    for prediction, target in zip(predictions, targets):
        if prediction == target:
            correct += 1
    return correct / len(targets)


print(accuracy(["cat", "dog", "cat", "cat"], ["cat", "dog", "dog", "cat"]))


# Task 3: split a long program into two functions
def words_of(text):
    """Return the words of a text in small letters."""
    return text.lower().split()


def longest_word(text):
    """Return the longest word of a text."""
    longest = ""
    for word in words_of(text):
        if len(word) > len(longest):
            longest = word
    return longest


print(longest_word("Attention is all you need"))
