"""Lesson 13: answers to the tasks. Try first."""

# Task 1: the three best scores, the best one first
scores = [70, 95, 80, 60, 88]
print(sorted(scores, reverse=True)[:3])

# Task 2: keep the best loss of every epoch
losses = [0.9, 0.6, 0.7, 0.4, 0.5]
best = losses[0]
history = []
for loss in losses:
    best = min(best, loss)
    history.append(best)
print(history)

# Task 3: the average of every row
grades = [[8, 10, 9], [6, 7, 8]]
for row in grades:
    print(sum(row) / len(row))

# Optional 4: the biggest pixel and its place
image = [[0, 3, 1], [2, 9, 4]]
biggest = image[0][0]
place = [0, 0]
for r, row in enumerate(image):
    for c, pixel in enumerate(row):
        if pixel > biggest:
            biggest = pixel
            place = [r, c]
print(biggest, place)
