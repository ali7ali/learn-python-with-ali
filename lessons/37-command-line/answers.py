"""Lesson 37: answers to the tasks. Try first.

Run: uv run answers.py story.txt --top 2 --lower
"""

import argparse
import logging
from collections import Counter
from pathlib import Path

log = logging.getLogger("words")


def main(arguments=None):
    """Count the most common words of a file."""
    parser = argparse.ArgumentParser(description="Count the words of a file.")
    parser.add_argument("file", type=Path)
    parser.add_argument("--top", type=int, default=3, help="how many words to show")
    parser.add_argument("--lower", action="store_true", help="use small letters")
    options = parser.parse_args(arguments)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    if not options.file.exists():
        log.error("no such file: %s", options.file)
        return 1
    text = options.file.read_text(encoding="utf-8")
    if options.lower:
        text = text.lower()
    words = text.split()
    log.info("%d words", len(words))
    for word, count in Counter(words).most_common(options.top):
        print(word, count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
