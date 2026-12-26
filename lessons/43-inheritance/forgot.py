"""Lesson 43, step 2: what happens without super()?"""


class Model:
    def __init__(self, name):
        self.name = name

    def describe(self):
        return f"I am {self.name}"


class LineModel(Model):
    def __init__(self, name, weight):
        self.weight = weight


try:
    LineModel("line", 3).describe()
except AttributeError as error:
    print("AttributeError:", error)
