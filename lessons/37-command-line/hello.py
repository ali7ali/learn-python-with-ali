"""The smallest program with options. Run: uv run hello.py Sara --times 2"""

import argparse

parser = argparse.ArgumentParser(description="Say hello.")
parser.add_argument("name", help="who should be greeted")
parser.add_argument("--times", type=int, default=1, help="how often")
options = parser.parse_args()

for _ in range(options.times):
    print(f"Hello, {options.name}!")
