"""This program stops with a UnicodeDecodeError. Run: uv run broken.py"""

data = "café".encode("cp1252")
print(data)
print(data.decode("utf-8"))
