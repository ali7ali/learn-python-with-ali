"""Lesson 40: answers to the tasks. Try first."""


# Task 1: an average that grows
class Average:
    def __init__(self):
        self.total = 0
        self.count = 0

    def add(self, value):
        self.total += value
        self.count += 1

    def mean(self):
        if self.count == 0:
            return None
        return self.total / self.count


losses = Average()
print(losses.mean())
losses.add(0.9)
losses.add(0.5)
print(losses.mean())


# Task 2: every word gets a number
class Vocabulary:
    def __init__(self):
        self.ids = {}

    def add(self, word):
        if word not in self.ids:
            self.ids[word] = len(self.ids)
        return self.ids[word]


vocabulary = Vocabulary()
print([vocabulary.add(word) for word in ["the", "cat", "the", "dog"]])


# Task 3: count the objects
class Robot:
    count = 0

    def __init__(self, name):
        self.name = name
        Robot.count += 1


Robot("Ada")
Robot("Bob")
print(Robot.count)
