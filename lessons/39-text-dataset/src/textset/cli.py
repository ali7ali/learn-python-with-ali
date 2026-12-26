"""The command-line tool."""

import argparse
import json
import logging
from pathlib import Path

from textset.clean import paragraphs
from textset.dataset import split, unique

log = logging.getLogger("textset")


def write_jsonl(path: Path, texts: list[str]) -> None:
    """Write one JSON record for each text."""
    with path.open("w", encoding="utf-8") as file:
        for text in texts:
            file.write(json.dumps({"text": text}, ensure_ascii=False) + "\n")


def build(raw: Path, out: Path, percent: int) -> dict[str, int]:
    """Build the dataset, and return the statistics."""
    texts = []
    files = sorted(raw.glob("*.txt"))
    for path in files:
        try:
            texts += paragraphs(path.read_text(encoding="utf-8"))
        except UnicodeDecodeError:
            log.warning("skipped %s: not UTF-8", path.name)

    kept = unique(texts)
    train, test = split(kept, percent)
    out.mkdir(parents=True, exist_ok=True)
    write_jsonl(out / "train.jsonl", train)
    write_jsonl(out / "test.jsonl", test)

    stats = {
        "files": len(files),
        "paragraphs": len(texts),
        "duplicates": len(texts) - len(kept),
        "train": len(train),
        "test": len(test),
        "words": sum(len(text.split()) for text in kept),
    }
    (out / "stats.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")
    return stats


def main(arguments: list[str] | None = None) -> int:
    """Read the options, and build the dataset."""
    parser = argparse.ArgumentParser(description="Turn raw text files into a clean dataset.")
    parser.add_argument("raw", type=Path, help="folder with .txt files")
    parser.add_argument("out", type=Path, help="folder for the dataset")
    parser.add_argument("--test", type=int, default=20, help="percent of test data")
    options = parser.parse_args(arguments)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    if not options.raw.is_dir():
        log.error("no such folder: %s", options.raw)
        return 1
    for name, value in build(options.raw, options.out, options.test).items():
        print(f"{name:<11}{value:>5}")
    return 0
