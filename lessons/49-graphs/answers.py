"""Lesson 49: answers to the tasks. Try first."""

import heapq
from collections import deque


# Task 1: undo
class Editor:
    def __init__(self):
        self.text = ""
        self.old = []

    def write(self, more):
        self.old.append(self.text)
        self.text += more

    def undo(self):
        if self.old:
            self.text = self.old.pop()


editor = Editor()
editor.write("Hello")
editor.write(" wrold")
editor.undo()
editor.write(" world")
print(editor.text)


# Task 2: the k longest words
def longest(words, k):
    return heapq.nlargest(k, words, key=len)


print(longest(["a", "transformer", "model", "attention"], 2))

# Task 3: the shortest way out of a maze
MAZE = ["S.#.", ".##.", "...E"]


def steps_to_exit(maze):
    distance = {(0, 0): 0}
    queue = deque([(0, 0)])
    while queue:
        row, column = queue.popleft()
        if maze[row][column] == "E":
            return distance[row, column]
        for r, c in [(row + 1, column), (row - 1, column), (row, column + 1), (row, column - 1)]:
            inside = 0 <= r < len(maze) and 0 <= c < len(maze[0])
            if inside and maze[r][c] != "#" and (r, c) not in distance:
                distance[r, c] = distance[row, column] + 1
                queue.append((r, c))
    return None


print(steps_to_exit(MAZE))
