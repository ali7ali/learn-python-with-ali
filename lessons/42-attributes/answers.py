"""Lesson 42: answers to the tasks. Try first."""


# Task 1: accuracy is always right
class Score:
    def __init__(self, right, total):
        self.right = right
        self.total = total

    @property
    def accuracy(self):
        return self.right / self.total


score = Score(8, 10)
score.right = 9
print(score.accuracy)


# Task 2: dropout must be between 0 and 1
class Settings:
    def __init__(self, dropout):
        self.dropout = dropout

    @property
    def dropout(self):
        return self._dropout

    @dropout.setter
    def dropout(self, value):
        if not 0 <= value < 1:
            raise ValueError(f"dropout must be at least 0 and below 1, not {value}")
        self._dropout = value


settings = Settings(0.1)
try:
    settings.dropout = 50
except ValueError as error:
    print(error)
print(settings.dropout)


# Task 3: an object that can be locked
class Locked:
    def __setattr__(self, name, value):
        if vars(self).get("locked"):
            raise AttributeError(f"locked: {name} can't change")
        object.__setattr__(self, name, value)


config = Locked()
config.lr = 0.1
config.locked = True
try:
    config.lr = 0.5
except AttributeError as error:
    print(error)
print(config.lr)
