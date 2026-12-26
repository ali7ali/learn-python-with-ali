"""Why == is dangerous for floats. Run: uv run floats.py"""

import math

print(0.1 + 0.2 == 0.3)
print(0.1 + 0.2)
print(math.isclose(0.1 + 0.2, 0.3))
