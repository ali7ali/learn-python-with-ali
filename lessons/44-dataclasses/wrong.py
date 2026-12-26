"""Lesson 44, step 6: mypy finds this mistake. Check: uv run mypy wrong.py"""

from byte_tokenizer import WordCounter, length

length(WordCounter(), "café")
