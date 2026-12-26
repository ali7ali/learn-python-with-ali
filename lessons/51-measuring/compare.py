"""Before and after: same result, less time. Run: uv run compare.py"""

from time import perf_counter

import prepare
import prepare_fast

texts = prepare.load()
results = []
for module in [prepare, prepare_fast]:
    start = perf_counter()
    results.append([module.encode(module.clean(text)) for text in texts])
    print(f"{module.__name__}: {(perf_counter() - start) * 1000:.1f} ms")

print("same result:", results[0] == results[1])
