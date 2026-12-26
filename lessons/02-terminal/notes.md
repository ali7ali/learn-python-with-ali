## 1. The question

You run `uv run hello.py`, and the terminal says `No such file or directory`. But you can see the file in your folder. Who is wrong? On Windows, the message is `program not found`. It means the same.

## 2. The six steps

| Step | Command | What it does |
| --- | --- | --- |
| 1. Where | `pwd` | Shows the folder where you are |
| 2. Look | `ls` | Lists files and folders here |
| 3. Move | `cd lesson-01` and `cd ..` | Goes into a folder, and one folder up |
| 4. Paths | `lesson-01/hello.py` | The address of a file |
| 5. Run | `uv run hello.py` | Runs a program from this folder |
| 6. Stop | Ctrl + C | Stops a program, also on a Mac |

**The answer:** nobody is wrong. The terminal looks in another folder. Type `pwd` and `ls`. If the file is not in the list, go to its folder with `cd`, or give the path.

These commands work in PowerShell on Windows, and in the Terminal on Mac and Linux. In PowerShell, `pwd` and `ls` show a small table, but the information is the same. In the old Windows program "Command Prompt", `ls` and `pwd` do not work, so use PowerShell.

## 3. Paths

| | Mac and Linux | Windows |
| --- | --- | --- |
| Starts with | `/` | a letter, such as `C:` |
| Example | `/home/sara/python-course` | `C:\Users\sara\python-course` |
| Home folder | `/home/sara` (Linux), `/Users/sara` (Mac) | `C:\Users\sara` |

- **Absolute path:** the full address. It works from everywhere.
- **Relative path:** starts in the folder where you are.
- PowerShell and Python also accept `/` on Windows, so the course always writes `/`.

## 4. One home for your code

```
mkdir python-course
cd python-course
mkdir lesson-01
```

Use names without spaces. In VS Code, open the whole project folder, and then open the terminal there. It starts in the right place.

## 5. Two keys that save time

- **Tab** completes a name.
- **Arrow up** brings back the last command.

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| Running from the wrong folder | `cd lesson-01`, then run |
| `cd my code` | `cd "my code"`, or a name without a space |
| `cd` after `>>>` | Leave Python with `exit()` first |
| `Lesson-01` instead of `lesson-01` | On Linux, big and small letters are different |

## 7. Your turn

1. Make a folder `practice`, go inside, and check where you are.
2. Go one folder up, and look around.
3. Start `endless.py`, and stop it.

## 8. Check yourself

1. What does `cd ..` do?
2. What is the difference between an absolute and a relative path?
3. Which two commands do you type when a file is not found?

## Answers

**Tasks:** 1. `mkdir practice`, `cd practice`, `pwd`. 2. `cd ..`, `ls`. 3. `uv run endless.py`, then Ctrl + C.

**Check yourself:** 1. It goes one folder up. 2. An absolute path is the full address, a relative path starts where you are. 3. `pwd` and `ls`.

## Read more

- [The Missing Semester, by MIT](https://missing.csail.mit.edu/), free course about the terminal
- [Aliases in PowerShell](https://learn.microsoft.com/en-us/powershell/scripting/learn/shell/using-aliases)
