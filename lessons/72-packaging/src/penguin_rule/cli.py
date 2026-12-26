import argparse
from importlib.metadata import version

from penguin_rule import guess


def main() -> None:
    parser = argparse.ArgumentParser(prog="penguin-rule", description=guess.__doc__)
    parser.add_argument("length", type=float, help="length of the bill in mm")
    parser.add_argument("depth", type=float, help="depth of the bill in mm")
    parser.add_argument("--version", action="version", version=version("penguin-rule"))
    options = parser.parse_args()
    try:
        print(guess(options.length, options.depth))
    except ValueError as error:
        parser.error(str(error))
