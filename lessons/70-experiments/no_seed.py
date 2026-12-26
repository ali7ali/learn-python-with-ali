"""The same program, three times. Run: uv run no_seed.py"""

from experiment import Settings, run

for _ in range(3):
    print(round(run(Settings(seed=None)), 3))
