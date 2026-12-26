"""Lesson 15: the shape of an array is a tuple."""

import numpy as np

images = np.zeros((32, 3, 224, 224))
print(images.shape)
print(type(images.shape))

batch, channels, height, width = images.shape
print(batch, "images,", height, "x", width, "pixels")
