## 1. The question

Three people are waiting. Who is next? The first one, the last one, or the most important one? For each answer, there is a container.

## 2. The six steps

| Step | What we learn | Tool |
| --- | --- | --- |
| 1. Stack | The last one first | a list: `append`, `pop` |
| 2. Queue | The first one first | `deque`: `append`, `popleft` |
| 3. Heap | The smallest one first | `heapq`: `heappush`, `heappop` |
| 4. Graph | The shortest way | BFS, with a queue |
| 5. Deep | Follow one path to its end | DFS, with recursion |
| 6. Order | First what it needs, then the job | topological order |

## 3. What do they cost?

| Container | Put in | Take out |
| --- | --- | --- |
| Stack (list) | O(1) | O(1) |
| Queue (deque) | O(1) | O(1) |
| Heap | O(log n) | O(log n) |
| A list as a queue | O(1) | O(n), so better not |

## 4. BFS: how far away is everybody?

```python
from collections import deque


def bfs(graph, start):
    distance = {start: 0}
    queue = deque([start])
    while queue:
        person = queue.popleft()
        for friend in graph[person]:
            if friend not in distance:
                distance[friend] = distance[person] + 1
                queue.append(friend)
    return distance


friends = {"Sara": ["Omar"], "Omar": ["Sara", "Adam"], "Adam": ["Omar"]}
print(bfs(friends, "Sara"))  # {'Sara': 0, 'Omar': 1, 'Adam': 2}
```

A graph is a dictionary: for each thing, a list of its neighbors.

## 5. BFS or DFS?

| | BFS | DFS |
| --- | --- | --- |
| Uses | A queue | A stack, or recursion |
| Goes | Wide: first all the near ones | Deep: one path to its end |
| Good for | The shortest way | Visiting everything, finding an order |

## 6. In AI: the order of autograd

`backward_order.py` puts a small calculation in order. Each value comes behind the values that it is made from. The training walks through this order from the back. The AI course shows what it calculates on the way.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `queue.pop(0)` with a list | `queue.popleft()` with a deque |
| You forget which ones you have seen | A set, or a dictionary with distances |
| You print a heap and expect it to be sorted | Take the values out with `heappop` |
| DFS for the shortest way | BFS |

## 8. Your turn

1. A text editor with undo.
2. The k longest words.
3. The shortest way out of a maze.

## 9. Check yourself

1. You press "back" in your browser. Is that a stack or a queue?
2. How do you get the largest value first from a heap?
3. Job A needs B, and B needs A. Which order is right?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. A stack: the last page comes first. 2. Save the negative number, or use `heapq.nlargest`. Since Python 3.14, there is also `heapq.heappush_max`. 3. None. It's a circle, and `graphlib` gives a `CycleError`.

## Read more

- [collections.deque](https://docs.python.org/3/library/collections.html#collections.deque)
- [heapq](https://docs.python.org/3/library/heapq.html)
- [graphlib](https://docs.python.org/3/library/graphlib.html)
