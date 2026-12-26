"""Lesson 50: answers to the tasks. Try first."""

import sys
from array import array


# Task 1: which function has more instructions? Look at dis.dis(short) and dis.dis(long).
def short(a, b):
    return a + b


def long(a, b):
    result = a + b
    return result


print(len(long.__code__.co_code) >= len(short.__code__.co_code))

# Task 2: how much space do 1000 numbers need?
numbers = [i + 1000 for i in range(1000)]
as_list = sys.getsizeof(numbers) + sum(sys.getsizeof(number) for number in numbers)
as_array = sys.getsizeof(array("q", numbers))
print(as_list, as_array)


# Task 3: who is freed first?
class Box:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print("free", self.name)


def work():
    Box("one")
    box = Box("two")
    print("end of work", box.name)


work()
