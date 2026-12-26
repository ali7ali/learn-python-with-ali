"""A training program with options. Run: uv run train.py --help"""

import argparse
import logging
import tomllib
from pathlib import Path

log = logging.getLogger("train")


def read_options(arguments=None):
    """Read the options from the command line."""
    parser = argparse.ArgumentParser(description="Train a very small model.")
    parser.add_argument("data", help="the file with the training text")
    parser.add_argument("--epochs", type=int, default=3, help="times through the data")
    parser.add_argument("--lr", type=float, help="learning rate")
    parser.add_argument("--config", type=Path, help="a TOML file with settings")
    parser.add_argument("--verbose", action="store_true", help="show more details")
    return parser.parse_args(arguments)


def read_settings(options):
    """Put the settings together: defaults, then the file, then the command line."""
    settings = {"lr": 0.01, "batch_size": 32}
    if options.config:
        settings |= tomllib.loads(options.config.read_text(encoding="utf-8"))
    if options.lr is not None:
        settings["lr"] = options.lr
    return settings


def main(arguments=None):
    """Read the options, and pretend to train."""
    options = read_options(arguments)
    level = logging.DEBUG if options.verbose else logging.INFO
    logging.basicConfig(level=level, format="%(levelname)s %(message)s")

    settings = read_settings(options)
    log.info("data %s, settings %s", options.data, settings)
    loss = 1.0
    for epoch in range(1, options.epochs + 1):
        loss *= 0.6
        log.debug("epoch %d is running", epoch)
        log.info("epoch %d loss %.3f", epoch, loss)
    if loss > 0.5:
        log.warning("the loss is still high")


if __name__ == "__main__":
    main()
