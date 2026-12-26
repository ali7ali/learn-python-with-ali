"""More tries, a better answer. Run: uv run how_sure.py"""

import numpy as np

rng = np.random.default_rng(0)

for tries in [100, 10_000, 1_000_000]:
    results = [(rng.random(tries) < 0.5).mean() for _ in range(20)]
    print(f"{tries:>9,} {min(results):.4f} {max(results):.4f}")
