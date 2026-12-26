## 1. The question

The program works on your computer, and a friend gets `ModuleNotFoundError`. How does a project bring its packages along? With an environment, and two small files.

## 2. The six steps

| Step | What we learn | Command |
| --- | --- | --- |
| 1. Project | Start a project | `uv init my-model` |
| 2. Add | Install a package, and write it down | `uv add numpy` |
| 3. Environment | A box for each project | `.venv` |
| 4. Lock file | The exact versions | `uv.lock` |
| 5. Rebuild | The same box on another computer | `uv sync` |
| 6. Other tools | pip and conda | `pip install -r requirements.txt` |

## 3. The files of a project

| File | For whom | Into Git? |
| --- | --- | --- |
| `pyproject.toml` | People: what the project needs | Yes |
| `uv.lock` | The machine: the exact versions of all packages | Yes, never change it by hand |
| `.python-version` | uv: which Python | Yes |
| `.venv` | Only your computer | No |
| `src/my_model/` | Your code | Yes |

Since version 0.12, `uv init` makes a package in the folder `src`. Older versions make one file, `main.py`. If you want only a simple file, `uv init --bare` makes just the `pyproject.toml`, and you add your files yourself.

## 4. The commands

| Command | What it does |
| --- | --- |
| `uv init name` | Starts a project |
| `uv add numpy` | Adds a package |
| `uv add --dev pytest` | Adds a package that only the developers need |
| `uv remove numpy` | Takes a package out |
| `uv sync` | Builds the environment from the lock file |
| `uv run file.py` | Runs a file in the environment |
| `uv tree` | Shows which package needs which |
| `uv add -r requirements.txt` | Reads an older list of packages |

## 5. The same with other tools

| Job | uv | pip | conda |
| --- | --- | --- | --- |
| Make a box | automatic | `python -m venv .venv` | `conda create -n my-model python` |
| Switch it on | not needed | `source .venv/bin/activate` | `conda activate my-model` |
| Add a package | `uv add numpy` | `pip install numpy` | `conda install numpy` |
| Build it again | `uv sync` | `pip install -r requirements.txt` | `conda env create -f environment.yml` |

On Windows, you switch on a pip environment with `.venv\Scripts\activate`. Use one tool per project.

## 6. In AI: run somebody else's code

1. Read the `README.md`.
2. Look for `uv.lock` (then `uv sync`), `pyproject.toml`, `requirements.txt` or `environment.yml`.
3. Build the box.
4. Print the versions, for example with `versions.py` from this lesson.
5. Only then, start the program.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| Packages for the whole computer | Work in a project, with `uv add` |
| `python train.py` without the environment | `uv run train.py` |
| Sending `.venv` to a friend | Send `pyproject.toml` and `uv.lock` |
| A typing mistake in the name of a package | Look at the page on pypi.org first |

## 8. Your turn

1. Make your own project, and add numpy.
2. Delete `.venv`, and build it again.
3. Look at `uv tree`: which packages came with pytest?

## 9. Check yourself

1. Which file says what you want, and which one says what you really have?
2. Why should `.venv` not go into Git?
3. What does `uv sync` do?

## Answers

**Tasks:** see `answers.md`.

**Check yourself:** 1. `pyproject.toml` and `uv.lock`. 2. It is large, it only works on your computer, and everybody can build it again. 3. It builds the environment with exactly the versions from the lock file.

## Read more

- [uv: working on projects](https://docs.astral.sh/uv/guides/projects/)
- [Python packaging guide: pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
- [venv](https://docs.python.org/3/library/venv.html)
- [PyPI, the place for packages](https://pypi.org)
