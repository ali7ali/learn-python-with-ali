"""Lesson 49: stacks, queues, heaps and graphs. Run: uv run lesson.py"""

import heapq
from collections import deque


# Step 1: a stack. The last one in is the first one out.
def brackets_ok(code):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for sign in code:
        if sign in "([{":
            stack.append(sign)
        elif sign in pairs and (not stack or stack.pop() != pairs[sign]):
            return False
    return not stack


print(brackets_ok("print(a[0])"), brackets_ok("print(a[0)]"))

# Step 2: a queue. The first one in is the first one out.
queue = deque(["Sara", "Omar"])
queue.append("Lina")
print(queue.popleft(), queue)

# Step 3: a heap. The smallest one is always first.
jobs = []
heapq.heappush(jobs, (3, "backup"))
heapq.heappush(jobs, (1, "fix the bug"))
heapq.heappush(jobs, (2, "train"))
print(heapq.heappop(jobs))
print(heapq.nlargest(2, [0.02, 0.42, 0.17, 0.21]))

# Step 4: a graph, and BFS
friends = {
    "Sara": ["Omar", "Lina"],
    "Omar": ["Sara", "Adam"],
    "Lina": ["Sara", "Adam"],
    "Adam": ["Omar", "Lina", "Noor"],
    "Noor": ["Adam"],
}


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


print(bfs(friends, "Sara"))


# Step 5: DFS
def dfs(graph, person, seen=None):
    if seen is None:
        seen = []
    seen.append(person)
    for friend in graph[person]:
        if friend not in seen:
            dfs(graph, friend, seen)
    return seen


print(dfs(friends, "Sara"))

# Step 6: what comes first?
needs = {
    "train": ["clean", "config"],
    "clean": ["download"],
    "test": ["train"],
    "download": [],
    "config": [],
}


def order(needs):
    done = []

    def visit(job):
        if job in done:
            return
        for other in needs[job]:
            visit(other)
        done.append(job)

    for job in needs:
        visit(job)
    return done


print(order(needs))
