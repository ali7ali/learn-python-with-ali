# Lesson 49: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. A class `Editor` with the methods `write(more)` and `undo()`. | Before each change, put the old text on a stack. | `Hello world`, after you wrote and removed ` wrold` |
| 2. `longest(words, k)`: the k longest words, without sorting all of them. | `heapq.nlargest` takes a key. | `['transformer', 'attention']` |
| 3. A maze: `["S.#.", ".##.", "...E"]`. How many steps is it from S to E? | BFS. A place is a tuple `(row, column)`. Its neighbors are up, down, left and right. Skip the walls `#`, and stay inside. | `5` |

## Harder, optional

4. In task 3, return the way, and not only the number of steps. Save for each place where you came from.
5. Write DFS without recursion, with your own stack.
