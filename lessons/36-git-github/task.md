# Lesson 36: tasks

These tasks are for the terminal. First do "Before you start" in the study notes. Work outside of the course folder. The answers are in `answers.md`.

## Task 1: three commits

1. Go into your project from lesson 28. `uv init` already made it a Git project.
2. Look: `git status`. Then save everything: `git add .` and `git commit -m "Start the project"`.
3. Change something small, look with `git diff`, and save it. Do this two times.
4. `git log --oneline` now shows three lines.

## Task 2: a conflict on purpose

1. Write `lr = 0.01` into a file `settings.py`, and commit it.
2. `git switch -c try-high`. Change the line to `lr = 0.1`, and commit.
3. `git switch main`. Change the same line to `lr = 0.001`, and commit.
4. `git merge try-high`. You should see `CONFLICT (content): Merge conflict in settings.py`.
5. Choose a value, delete the signs, `git add settings.py`, `git commit`.

## Task 3: GitHub

1. Check that there is no secret and no private file in your project: `git ls-files` shows everything that Git knows.
2. Make a new, empty repository on [github.com](https://github.com/new). Choose "Private", if you are not sure.
3. Copy the two commands from the page: `git remote add origin ...` and `git push -u origin main`.
4. Reload the page. You should see your files.

## Harder, optional

4. Make a branch, change the README, push the branch, and open a pull request to your own project. Read it as if somebody else had written it. Then merge it.
5. In a test project: how do you undo a commit without deleting it? Look at `git revert`.
