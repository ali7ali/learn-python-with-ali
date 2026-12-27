# Learn Python with Ali

A free Python course on YouTube, from zero to your own published Python tool. It is made for students who will specialize in AI, and it prepares you for the next course, *Learn AI with Ali: Build AI from Scratch*.

All 75 lessons are on YouTube, with English captions. [Start with lesson 01](https://www.youtube.com/watch?v=YehkaTegd5Y&list=PLIx1Q_LlxN1c).

- [YouTube playlist](https://www.youtube.com/playlist?list=PLIx1Q_LlxN1c): all videos of the course
- [Syllabus](syllabus/SYLLABUS.md): all lessons and what you will learn
- [Sources and licences](syllabus/SOURCES.md)

## Start

1. Install [uv](https://docs.astral.sh/uv/). It also installs Python for you.
2. Get the course files and test them. If you do not have Git yet, choose **Code**, then **Download ZIP** on this page instead of the first line.

```
git clone https://github.com/ali7ali/learn-python-with-ali.git
cd learn-python-with-ali
uv sync
uv run pytest
```

The course uses Python 3.14. The code also has to run on Python 3.12 and later. We tested all lessons with 3.14 and 3.15. PyTorch is only needed for a few lessons in Part 9: `uv sync --group ai`.

## Lessons

### Part 1: First steps

| Lesson | Video | Files |
| --- | --- | --- |
| 01 | [What Python is, and why AI uses it](https://www.youtube.com/watch?v=YehkaTegd5Y&list=PLIx1Q_LlxN1c) | [01-what-is-python](lessons/01-what-is-python) |
| 02 | [The terminal and your project folder](https://www.youtube.com/watch?v=lZqVTyP40Kg&list=PLIx1Q_LlxN1c) | [02-terminal](lessons/02-terminal) |
| 03 | [Values, variables and types](https://www.youtube.com/watch?v=epnzPvaBPsw&list=PLIx1Q_LlxN1c) | [03-values-variables-types](lessons/03-values-variables-types) |
| 04 | [Numbers and precision](https://www.youtube.com/watch?v=KJTU3-wcaZ4&list=PLIx1Q_LlxN1c) | [04-numbers](lessons/04-numbers) |
| 05 | [Text and f-strings](https://www.youtube.com/watch?v=_Jne-unmKGc&list=PLIx1Q_LlxN1c) | [05-strings](lessons/05-strings) |
| 06 | [Input, output and errors](https://www.youtube.com/watch?v=gjYMjPkIdIA&list=PLIx1Q_LlxN1c) | [06-errors](lessons/06-errors) |
| 07 | [Decisions](https://www.youtube.com/watch?v=SFfcRsrMP5M&list=PLIx1Q_LlxN1c) | [07-decisions](lessons/07-decisions) |

### Part 2: Loops and problem solving

| Lesson | Video | Files |
| --- | --- | --- |
| 08 | [for loops and range](https://www.youtube.com/watch?v=6LFDvmq-iRQ&list=PLIx1Q_LlxN1c) | [08-for-loops](lessons/08-for-loops) |
| 09 | [while, break and continue](https://www.youtube.com/watch?v=8zuUeF1ORRY&list=PLIx1Q_LlxN1c) | [09-while-loops](lessons/09-while-loops) |
| 10 | [Debugging like an engineer](https://www.youtube.com/watch?v=x_6GK2OT0Y4&list=PLIx1Q_LlxN1c) | [10-debugging](lessons/10-debugging) |
| 11 | [Algorithms that search for an answer](https://www.youtube.com/watch?v=HDnoR8Z-Ark&list=PLIx1Q_LlxN1c) | [11-algorithms](lessons/11-algorithms) |
| 12 | [Project 1: the computer guesses your number](https://www.youtube.com/watch?v=udzMO8zAZ2s&list=PLIx1Q_LlxN1c) | [12-guessing-game](lessons/12-guessing-game) |

### Part 3: Data structures

| Lesson | Video | Files |
| --- | --- | --- |
| 13 | [Lists](https://www.youtube.com/watch?v=o_7sekefyCM&list=PLIx1Q_LlxN1c) | [13-lists](lessons/13-lists) |
| 14 | [Mutability, aliasing and copies](https://www.youtube.com/watch?v=dB_M26hHEPs&list=PLIx1Q_LlxN1c) | [14-copies](lessons/14-copies) |
| 15 | [Tuples and unpacking](https://www.youtube.com/watch?v=AR8QZ3dVDNY&list=PLIx1Q_LlxN1c) | [15-tuples](lessons/15-tuples) |
| 16 | [Dictionaries](https://www.youtube.com/watch?v=HT2xb-JwJug&list=PLIx1Q_LlxN1c) | [16-dictionaries](lessons/16-dictionaries) |
| 17 | [Sets, Counter and defaultdict](https://www.youtube.com/watch?v=2oxeIGKyg_M&list=PLIx1Q_LlxN1c) | [17-sets-counter](lessons/17-sets-counter) |
| 18 | [Comprehensions](https://www.youtube.com/watch?v=JxnUaCxWVas&list=PLIx1Q_LlxN1c) | [18-comprehensions](lessons/18-comprehensions) |
| 19 | [Project 2: a text generator that only counts](https://www.youtube.com/watch?v=9cdIUxRAMiM&list=PLIx1Q_LlxN1c) | [19-text-generator](lessons/19-text-generator) |

### Part 4: Functions in depth

| Lesson | Video | Files |
| --- | --- | --- |
| 20 | [Functions](https://www.youtube.com/watch?v=qdOFSKJ6rmI&list=PLIx1Q_LlxN1c) | [20-functions](lessons/20-functions) |
| 21 | [Arguments](https://www.youtube.com/watch?v=wIcxmuHzFvw&list=PLIx1Q_LlxN1c) | [21-arguments](lessons/21-arguments) |
| 22 | [Scope and closures](https://www.youtube.com/watch?v=ZYa_nSSN5_k&list=PLIx1Q_LlxN1c) | [22-closures](lessons/22-closures) |
| 23 | [Functions as values](https://www.youtube.com/watch?v=A02ddsSo9dM&list=PLIx1Q_LlxN1c) | [23-functions-as-values](lessons/23-functions-as-values) |
| 24 | [Recursion and trees](https://www.youtube.com/watch?v=088X-vuyYbI&list=PLIx1Q_LlxN1c) | [24-recursion](lessons/24-recursion) |
| 25 | [Iterators and generators](https://www.youtube.com/watch?v=yI0RalbOGK8&list=PLIx1Q_LlxN1c) | [25-generators](lessons/25-generators) |
| 26 | [Decorators and context managers](https://www.youtube.com/watch?v=ZBT9QZZkbeU&list=PLIx1Q_LlxN1c) | [26-decorators](lessons/26-decorators) |

### Part 5: Programs you can trust

| Lesson | Video | Files |
| --- | --- | --- |
| 27 | [Modules and the standard library](https://www.youtube.com/watch?v=X7Gjdhzgx4g&list=PLIx1Q_LlxN1c) | [27-modules](lessons/27-modules) |
| 28 | [Environments and dependencies with uv](https://www.youtube.com/watch?v=9eAswQ0KJ0c&list=PLIx1Q_LlxN1c) | [28-environments](lessons/28-environments) |
| 29 | [Files and folders](https://www.youtube.com/watch?v=FL-GPQll2Lw&list=PLIx1Q_LlxN1c) | [29-files](lessons/29-files) |
| 30 | [Unicode and bytes](https://www.youtube.com/watch?v=q4aBJEo11Og&list=PLIx1Q_LlxN1c) | [30-unicode](lessons/30-unicode) |
| 31 | [JSON, JSON Lines and CSV](https://www.youtube.com/watch?v=0CYw8f13aV4&list=PLIx1Q_LlxN1c) | [31-data-formats](lessons/31-data-formats) |
| 32 | [Regular expressions](https://www.youtube.com/watch?v=27zuDrX5VPA&list=PLIx1Q_LlxN1c) | [32-regular-expressions](lessons/32-regular-expressions) |
| 33 | [Exceptions](https://www.youtube.com/watch?v=ewzLxGJ_GG4&list=PLIx1Q_LlxN1c) | [33-exceptions](lessons/33-exceptions) |
| 34 | [Testing with pytest](https://www.youtube.com/watch?v=HHsf5QvBhcU&list=PLIx1Q_LlxN1c) | [34-testing](lessons/34-testing) |
| 35 | [Type hints and clean code](https://www.youtube.com/watch?v=hu37_PsrWgk&list=PLIx1Q_LlxN1c) | [35-type-hints](lessons/35-type-hints) |
| 36 | [Git and GitHub](https://www.youtube.com/watch?v=BlnCruQQxhg&list=PLIx1Q_LlxN1c) | [36-git-github](lessons/36-git-github) |
| 37 | [Command-line programs and logging](https://www.youtube.com/watch?v=cZ_4Ra5hF7w&list=PLIx1Q_LlxN1c) | [37-command-line](lessons/37-command-line) |
| 38 | [Working with an AI coding assistant](https://www.youtube.com/watch?v=9Cte64HWey4&list=PLIx1Q_LlxN1c) | [38-ai-assistant](lessons/38-ai-assistant) |
| 39 | [Project 3: build a clean text dataset](https://www.youtube.com/watch?v=-aWt38n7HK0&list=PLIx1Q_LlxN1c) | [39-text-dataset](lessons/39-text-dataset) |

### Part 6: Object-oriented Python

| Lesson | Video | Files |
| --- | --- | --- |
| 40 | [Classes and objects](https://www.youtube.com/watch?v=1A_-X1Vsvio&list=PLIx1Q_LlxN1c) | [40-classes](lessons/40-classes) |
| 41 | [Special methods](https://www.youtube.com/watch?v=EGMG0KLVxbI&list=PLIx1Q_LlxN1c) | [41-special-methods](lessons/41-special-methods) |
| 42 | [Properties and attribute access](https://www.youtube.com/watch?v=prNXfXJCImM&list=PLIx1Q_LlxN1c) | [42-attributes](lessons/42-attributes) |
| 43 | [Inheritance and composition](https://www.youtube.com/watch?v=ki-BRDYXudo&list=PLIx1Q_LlxN1c) | [43-inheritance](lessons/43-inheritance) |
| 44 | [Dataclasses, enums and protocols](https://www.youtube.com/watch?v=za_J42u5Kmo&list=PLIx1Q_LlxN1c) | [44-dataclasses](lessons/44-dataclasses) |
| 45 | [Project 4: build your own mini NumPy](https://www.youtube.com/watch?v=JwJHEIq1RiE&list=PLIx1Q_LlxN1c) | [45-mini-numpy](lessons/45-mini-numpy) |

### Part 7: Efficient Python

| Lesson | Video | Files |
| --- | --- | --- |
| 46 | [Big O: how code grows](https://www.youtube.com/watch?v=4KUzvesA_P8&list=PLIx1Q_LlxN1c) | [46-big-o](lessons/46-big-o) |
| 47 | [Searching and sorting](https://www.youtube.com/watch?v=Obc6Vqn1Nrk&list=PLIx1Q_LlxN1c) | [47-searching-sorting](lessons/47-searching-sorting) |
| 48 | [Hashing and memoization](https://www.youtube.com/watch?v=A5t4X2mbUBc&list=PLIx1Q_LlxN1c) | [48-hashing](lessons/48-hashing) |
| 49 | [Stacks, queues, heaps and graphs](https://www.youtube.com/watch?v=ms60XOQ2gGo&list=PLIx1Q_LlxN1c) | [49-graphs](lessons/49-graphs) |
| 50 | [How Python runs your code](https://www.youtube.com/watch?v=bhI20_nrWT8&list=PLIx1Q_LlxN1c) | [50-how-python-runs](lessons/50-how-python-runs) |
| 51 | [Measuring speed and memory](https://www.youtube.com/watch?v=EGPnRCu6Gcc&list=PLIx1Q_LlxN1c) | [51-measuring](lessons/51-measuring) |
| 52 | [Threads and processes](https://www.youtube.com/watch?v=hsX6EcE2JuA&list=PLIx1Q_LlxN1c) | [52-threads-processes](lessons/52-threads-processes) |
| 53 | [Async programs](https://www.youtube.com/watch?v=hzbnUxmrE2o&list=PLIx1Q_LlxN1c) | [53-async](lessons/53-async) |

### Part 8: Scientific Python and data

| Lesson | Video | Files |
| --- | --- | --- |
| 54 | [Notebooks: Jupyter and Colab](https://www.youtube.com/watch?v=AseJ1AyvLsw&list=PLIx1Q_LlxN1c) | [54-notebooks](lessons/54-notebooks) |
| 55 | [NumPy arrays](https://www.youtube.com/watch?v=-xP-phHJlyw&list=PLIx1Q_LlxN1c) | [55-numpy-arrays](lessons/55-numpy-arrays) |
| 56 | [Indexing, views and copies](https://www.youtube.com/watch?v=GnKo1Hdk12g&list=PLIx1Q_LlxN1c) | [56-views](lessons/56-views) |
| 57 | [Broadcasting](https://www.youtube.com/watch?v=7Qm3iTgjGdc&list=PLIx1Q_LlxN1c) | [57-broadcasting](lessons/57-broadcasting) |
| 58 | [Axis, sums and statistics](https://www.youtube.com/watch?v=MKPkpnExxZ8&list=PLIx1Q_LlxN1c) | [58-axis](lessons/58-axis) |
| 59 | [Random numbers and simulation](https://www.youtube.com/watch?v=CNg9xwxRH9A&list=PLIx1Q_LlxN1c) | [59-random](lessons/59-random) |
| 60 | [Matrix products and einsum](https://www.youtube.com/watch?v=PxEwNKw0QxE&list=PLIx1Q_LlxN1c) | [60-matrix-products](lessons/60-matrix-products) |
| 61 | [Inside an array: memory and strides](https://www.youtube.com/watch?v=l7tAJf60S6w&list=PLIx1Q_LlxN1c) | [61-strides](lessons/61-strides) |
| 62 | [Charts with Matplotlib](https://www.youtube.com/watch?v=bIa_VMZGeQQ&list=PLIx1Q_LlxN1c) | [62-charts](lessons/62-charts) |
| 63 | [pandas: tables](https://www.youtube.com/watch?v=9hoiQSVdgLk&list=PLIx1Q_LlxN1c) | [63-pandas-tables](lessons/63-pandas-tables) |
| 64 | [pandas: group, join and reshape](https://www.youtube.com/watch?v=1c8B89JA2yM&list=PLIx1Q_LlxN1c) | [64-pandas-groups](lessons/64-pandas-groups) |
| 65 | [SQL for Python users](https://www.youtube.com/watch?v=zrN6pUvBSZ0&list=PLIx1Q_LlxN1c) | [65-sql](lessons/65-sql) |
| 66 | [Data from the web](https://www.youtube.com/watch?v=vsOU7AtYaFA&list=PLIx1Q_LlxN1c) | [66-web-data](lessons/66-web-data) |
| 67 | [Project 5: explore a real dataset](https://www.youtube.com/watch?v=c8ABDpqYqHY&list=PLIx1Q_LlxN1c) | [67-penguins](lessons/67-penguins) |

### Part 9: Ready to build AI

| Lesson | Video | Files |
| --- | --- | --- |
| 68 | [From a formula to code](https://www.youtube.com/watch?v=q_wLW2i1fyU&list=PLIx1Q_LlxN1c) | [68-formulas](lessons/68-formulas) |
| 69 | [A first look at PyTorch tensors](https://www.youtube.com/watch?v=QswymR_2w78&list=PLIx1Q_LlxN1c) | [69-tensors](lessons/69-tensors) |
| 70 | [Experiments you can repeat](https://www.youtube.com/watch?v=B2p3JSK3Jv8&list=PLIx1Q_LlxN1c) | [70-experiments](lessons/70-experiments) |
| 71 | [A small web service](https://www.youtube.com/watch?v=JJMSCebPD2w&list=PLIx1Q_LlxN1c) | [71-web-service](lessons/71-web-service) |
| 72 | [Packaging and automatic checks](https://www.youtube.com/watch?v=7KN7MVoe29c&list=PLIx1Q_LlxN1c) | [72-packaging](lessons/72-packaging) |
| 73 | [Reading real AI code](https://www.youtube.com/watch?v=ZGCf9R46Vq4&list=PLIx1Q_LlxN1c) | [73-reading-code](lessons/73-reading-code) |
| 74 | [Final project 1: an experiment tracker](https://www.youtube.com/watch?v=sYCkQPznl-k&list=PLIx1Q_LlxN1c) | [74-runlog](lessons/74-runlog) |
| 75 | [Final project 2: charts, web page, release](https://www.youtube.com/watch?v=NK4I5EJINwA&list=PLIx1Q_LlxN1c) | [75-release](lessons/75-release) |

## What is inside

| Folder | What is inside |
| --- | --- |
| `syllabus` | All lessons with their goals, and the sources |
| `lessons` | One folder per lesson |

In a lesson folder you usually find:

- `notes.md`: the study notes
- `task.md`: the small tasks, and `answers.py` or `answers.md` with the solutions
- the programs from the video, such as `lesson.py`
- `test_lesson.py`: checks that the programs still work

"Python" is a trademark of the Python Software Foundation. This course is independent and is not affiliated with the foundation.
