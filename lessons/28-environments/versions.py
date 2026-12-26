"""Show which Python and which packages this program uses. Run: uv run versions.py"""

import sys
from importlib.metadata import version

print("Python", sys.version.split()[0])
print("numpy", version("numpy"))
print("in an environment:", sys.prefix != sys.base_prefix)
