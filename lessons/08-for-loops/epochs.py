"""Lesson 08: the shape of a training program. Run: uv run epochs.py"""

images = 100
batch_size = 40

for epoch in range(1, 3):
    print("Epoch", epoch)
    for start in range(0, images, batch_size):
        stop = min(start + batch_size, images)
        print("  images", start, "to", stop - 1)
