# Lesson 72: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Run `uv build` in this folder. Which files are in the wheel? Are the tests in it? | `zipfile.ZipFile(wheel).namelist()` | `penguin_rule/rule.py` and others, but no tests |
| 2. Write `bump(version, change)`. The change is "break", "new" or "repair". | `map(int, version.split("."))`, then `match` | `0.2.0 1.4.3 2.0.0` |
| 3. Give one of your own projects a command. | `[project.scripts]`, then `uv sync` and `uv run my-command` | Your command works |

## Harder, optional

4. Make your own repository on GitHub, copy `github/tests.yml` to `.github/workflows/tests.yml`, and push. Is it green? Then break a test, push again, and look at the red one.
5. Publish a package on [TestPyPI](https://test.pypi.org), a place for practice.
