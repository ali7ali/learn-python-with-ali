"""Lesson 04: answers to the tasks. Try first."""

import math

# Task 1: 50,000 images in batches of 64
images = 50_000
batch_size = 64
print("Full batches:", images // batch_size)
print("Images left:", images % batch_size)

# Task 2: the average of 80, 90 and 100
print((80 + 90 + 100) / 3)

# Task 3: compare 0.1 * 3 with 0.3
print(0.1 * 3 == 0.3)
print(math.isclose(0.1 * 3, 0.3))

# Optional 4: down means towards the smaller number
print(-7 // 2)

# Optional 5: near zero, say how big the difference may be
print(math.isclose(0, 0.0000001, abs_tol=0.000001))
