"""Lesson 22: answers to the tasks. Try first."""


# Task 1: a function that makes greetings
def make_greeter(word):
    """Return a function that greets with this word."""

    def greet(name):
        return f"{word}, {name}!"

    return greet


hello = make_greeter("Hello")
salam = make_greeter("Salam")
print(hello("Sara"), salam("Omar"))


# Task 2: a counter with a start value
def make_counter(start):
    """Return a function that counts up from the start value."""
    count = start

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


tick = make_counter(100)
print(tick(), tick())


# Task 3: a running average
def make_average():
    """Return a function that gives the average of all values so far."""
    values = []

    def add(value):
        values.append(value)
        return sum(values) / len(values)

    return add


average = make_average()
print(average(4), average(8), average(6))
