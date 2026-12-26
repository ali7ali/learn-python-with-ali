"""Lesson 27: modules and the standard library. Run: uv run lesson.py"""

# Step 1 and 2: import your own file, in three ways
import random
import statistics
from datetime import date, timedelta

import tools
import tools as t
from tools import shorten

print(tools.shorten("Attention is all you need", 9))
print(t.LIMIT)
print(shorten("Hello"))

# Step 5: tools that Python already has
random.seed(7)
print(random.randint(1, 6), random.choice(["cat", "dog", "bird"]))
names = ["train", "test", "check"]
random.shuffle(names)
print(names)

start = date(2027, 1, 1)
end = date(2027, 6, 30)
print((end - start).days)
print(start + timedelta(days=100))
print(start.strftime("%d %B %Y"))

losses = [0.9, 0.5, 0.7]
print(statistics.mean(losses), statistics.median(losses))
