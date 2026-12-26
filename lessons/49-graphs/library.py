"""The same order from the standard library, and a circle. Run: uv run library.py"""

from graphlib import CycleError, TopologicalSorter

needs = {"train": ["clean", "config"], "clean": ["download"], "test": ["train"]}
print(list(TopologicalSorter(needs).static_order()))

try:
    list(TopologicalSorter({"a": ["b"], "b": ["a"]}).static_order())
except CycleError as error:
    print("CycleError:", error)
