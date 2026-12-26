## 1. The question

Two programs add the same ten million numbers. Both are written in Python. On our computer, one needs about 0.7 seconds, and the other about 0.007 seconds. So is Python slow or fast?

## 2. Install (step 2)

Copy one of these lines into the terminal.

**Windows**, in the program PowerShell:

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Mac and Linux**, in the program Terminal:

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Close the window and open a new one. Then check:

```
uv --version
```

If you see a version number, it works. Your number can be newer than the one in the video.

The editor is Visual Studio Code, from [code.visualstudio.com](https://code.visualstudio.com). In the editor, open Extensions, search for Python, and install the one published by Microsoft.

## 3. The five steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Idea | Python is a language, and also the program that reads it. | interpreter |
| 2. Install | uv installs Python for us. | `uv --version` |
| 3. Prompt | Ask Python one line at a time. | `>>> 7 * 6` |
| 4. File | Save a program, and run it from top to bottom. | `uv run hello.py` |
| 5. Speed | Python gives the order, compiled code does the work. | `array.sum()` |

**The answer:** Python is slow at many small steps, because it checks every step while the program runs. It is good at giving one big order to fast code. NumPy does the sum in compiled C code. PyTorch works in the same way, with C++ and the GPU.

## 4. The first program

```python
print("Hello, future AI engineer!")
print("Python is this many years old:", 2027 - 1991)
```

## 5. Prompt or file?

| Prompt | File |
| --- | --- |
| For a quick test | For a real program |
| Shows every result | Shows only what you `print` |
| Gone when you close it | Saved |

## 6. Common mistakes

| Mistake | Fix |
| --- | --- |
| `Print("Hi")` | `print("Hi")` with a small p |
| `print("Hi)` | A quote at the beginning and at the end |
| `7 * 6` in a file, and nothing appears | `print(7 * 6)` |
| `uv run hello.py` after `>>>` | Leave Python with `exit()` first |
| A change does not show up | Save the file before you run it |

## 7. Your turn

1. Change `hello.py`, so that it greets you by name.
2. In the prompt, calculate how many seconds one day has.
3. Fix this line: `print("I can fix this)`.

## 8. Check yourself

1. What are the two meanings of the word Python?
2. When do you use the prompt, and when a file?
3. Why is `array.sum()` faster than the loop?

## Answers

**Tasks:** 1. `print("Hello, Sara!")`. 2. `86400`. 3. `print("I can fix this")`.

**Check yourself:** 1. The language, and the program that runs it. 2. The prompt for a quick test, a file for a program you want to keep. 3. Python gives only one instruction, and compiled C code does all the steps.

## Read more

- [Install uv](https://docs.astral.sh/uv/getting-started/installation/)
- [The Python tutorial](https://docs.python.org/3/tutorial/index.html)
- [Think Python, 3rd edition](https://allendowney.github.io/ThinkPython/), free to read online
