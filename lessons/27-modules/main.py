"""Use our own package. Run: uv run main.py"""

from textkit.count import top_words

print(top_words("The cat sat. The dog sat. The end.", 2))
