# Lesson 36: answers

## Task 1

```
git add .
git commit -m "Start the project"
git diff
git commit -am "Print the version"
git commit -am "Explain the project in the README"
git log --oneline
```

The numbers in front are different on every computer:

```
9f3c2ab Explain the project in the README
51d0e77 Print the version
c07b1e4 Start the project
```

## Task 2

After `git merge try-high`, the file looks like this:

```
<<<<<<< HEAD
lr = 0.001
=======
lr = 0.1
>>>>>>> try-high
```

You choose, for example, the first value. Then the whole file is only:

```
lr = 0.001
```

```
git add settings.py
git commit -m "Merge try-high, and keep the low learning rate"
```

If you get lost: `git merge --abort`, and start again.

## Task 3

```
git remote add origin https://github.com/YOUR-NAME/my-first-project.git
git push -u origin main
```

GitHub asks you to sign in the first time. A normal password does not work in the terminal. A browser window opens, or you use the tool [GitHub CLI](https://cli.github.com) with `gh auth login`.
