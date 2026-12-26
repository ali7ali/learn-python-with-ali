## 1. The question

Which version of your code worked? With Git, there is only one file, and its whole history. And on GitHub, there is a copy for you and for others.

## 2. Before you start

1. Install Git: [git-scm.com](https://git-scm.com/downloads). On macOS, the command `git --version` can also start the installation.
2. Tell Git who you are. This name and address are in every commit, and on GitHub everybody can read them:

```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

GitHub can give you a private address for this. You find it in the settings, under Emails.

3. Use the name `main` for the first branch: `git config --global init.defaultBranch main`.

## 3. The six steps

| Step | What we learn | Command |
| --- | --- | --- |
| 1. Save | Make a commit | `git add`, `git commit` |
| 2. Look | What did I change? | `git diff`, `git log` |
| 3. Branch | Try an idea | `git switch -c lower-lr` |
| 4. Conflict | Two changes in one line | choose, `git add`, `git commit` |
| 5. GitHub | A copy on the internet | `git push` |
| 6. Pull request | Work together | on the website |

## 4. The commands

| Command | What it does |
| --- | --- |
| `git init` | Watch this folder |
| `git status` | What is new? What is chosen? |
| `git add train.py` | Choose a file |
| `git commit -m "..."` | Save the chosen files |
| `git commit -am "..."` | Choose and save all changed files that Git knows |
| `git diff` | Show the changes that are not chosen yet |
| `git log --oneline` | The history, short |
| `git switch -c name` | Make a branch, and go there |
| `git switch main` | Go back to main |
| `git merge name` | Bring a branch into this one |
| `git restore file` | Back to the last commit. Your new changes are gone! |
| `git merge --abort` | Stop a merge, and go back |
| `git push`, `git pull` | Send, and get |
| `git clone address` | Copy a whole project |

In older texts, you see `git checkout` for `switch` and `restore`. It still works.

## 5. Solve a conflict

```
<<<<<<< HEAD
lr = 0.001
=======
lr = 0.1
>>>>>>> try-high
```

1. Decide: the first one, the second one, or something new.
2. Delete the three lines with the signs.
3. `git add train.py`, then `git commit`.

## 6. In AI: what never goes into Git

A good `.gitignore` for an AI project:

```
.env
.venv/
__pycache__/
data/
checkpoints/
```

- **Secrets:** if a key was in a commit, make a new key at once. Deleting the line is not enough, because the old commit still has it.
- **Large files:** GitHub does not take files over 100 MB. Use Git LFS, or put models and data on Hugging Face.
- **One commit for each experiment:** with the settings and the result in the message.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| A message like "changes" | Say what the change does |
| One giant commit per week | One commit for each small thing |
| A secret in the code | `os.environ["API_KEY"]`, and `.env` in `.gitignore` |
| Fear of a conflict | `git merge --abort` brings you back |

## 8. Your turn

1. Make three commits, and look at the log.
2. Make a conflict on purpose, and solve it.
3. Put a small project on GitHub.

## 9. Check yourself

1. What is the difference between `git add` and `git commit`?
2. What is the difference between Git and GitHub?
3. You pushed a secret key by accident. What do you do first?

## Answers

**Tasks:** see `answers.md`.

**Check yourself:** 1. `add` chooses the files, and `commit` saves them. 2. Git is a program on your computer, and GitHub is a website for projects with Git. 3. Make the old key invalid, and get a new one.

## Read more

- [Pro Git, a free book](https://git-scm.com/book/en/v2)
- [GitHub: hello world](https://docs.github.com/en/get-started/start-your-journey/hello-world)
- [Files for .gitignore](https://github.com/github/gitignore)
