"""Lesson 70: answers to the tasks. Try first."""

import subprocess
from dataclasses import replace

import numpy as np
from experiment import Settings, run

# Task 1: is the difference real? 20 seeds for each side
base = Settings(neighbors=5)
plain = np.array([run(replace(base, seed=seed)) for seed in range(20)])
scaled = np.array([run(replace(base, seed=seed, scale=True)) for seed in range(20)])
print(plain.mean().round(3), scaled.mean().round(3), (scaled > plain).sum())

# Task 2: a wrong setting must stop at once
try:
    Settings(neighbours=3)
except TypeError as error:
    print(str(error).split("argument")[0] + "argument")


# Task 3: which version of the code was it?
def commit() -> str:
    command = ["git", "rev-parse", "--short", "HEAD"]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    return result.stdout.strip() if result.returncode == 0 else "no commit"


print(len(commit()) > 0)
