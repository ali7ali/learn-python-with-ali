## 1. Every file has its place

```text
pyproject.toml              the card of the package
README.md                   for people
LICENSE                     what may others do with it?
src/penguin_rule/           the code. Only this goes into the package
tests/                      the tests
.github/workflows/tests.yml the automatic checks
```

`uv init --package` makes the folders for you.

## 2. The card

```toml
[project]
name = "penguin-rule"        # with a minus
version = "0.1.0"
requires-python = ">=3.12"
license = "MIT"
dependencies = []

[project.scripts]
penguin-rule = "penguin_rule.cli:main"   # command = module:function
```

## 3. Build it, and try it like a stranger

```console
$ uv build
$ uvx --from dist/penguin_rule-0.1.0-py3-none-any.whl penguin-rule 38 18
Adelie
```

A wheel (`.whl`) is a zip file with your code and the card. `uvx` runs it in an empty environment.

## 4. Automatic checks

Copy `github/tests.yml` to `.github/workflows/tests.yml` in your own repository. After every push, GitHub runs the same commands as you: `uv sync --locked`, `uv run ruff check`, `uv run pytest`.

## 5. Version numbers

| Change | Example |
| --- | --- |
| It breaks old programs | 1.4.2 to 2.0.0 |
| Something new, the old still works | 1.4.2 to 1.5.0 |
| Only a repair | 1.4.2 to 1.4.3 |

Before 1.0.0, everything may still change.

## 6. A release

```console
$ uv version --bump minor
$ git commit -am "Version 0.2.0"
$ git tag v0.2.0
$ git push origin main v0.2.0
```

Then make a release from the tag on GitHub, and add the wheel. With `uv publish`, it goes to PyPI.
