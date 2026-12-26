# Learn Python with Ali

A free Python course on YouTube, from zero to your own published Python tool. It is made for students who will specialize in AI, and it prepares you for the next course, *Learn AI with Ali: Build AI from Scratch*.

Status: all 75 lessons are written. The videos are coming to the [YouTube playlist](https://www.youtube.com/playlist?list=PLIx1Q_LlxN1c).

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
