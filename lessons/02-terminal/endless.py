"""Lesson 02: a program that never ends. Stop it with Ctrl + C."""

import time

count = 0
while True:
    count = count + 1
    print("Step", count)
    time.sleep(1)
