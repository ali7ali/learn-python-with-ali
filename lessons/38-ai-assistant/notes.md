## 1. The question

An AI assistant writes code in seconds. It looks perfect, and it runs. But who checks it? You do. Here is a way that works every time.

## 2. The six steps

| Step | What we learn | In one sentence |
| --- | --- | --- |
| 1. Ask well | Say what you need | Input, output, an example, the limits |
| 2. Tests first | Your tests, not its tests | They say what you want |
| 3. Read | Every single line | Play computer with a small example |
| 4. Run | Let the tests decide | The tone of the answer tells you nothing |
| 5. Repair | Show it the exact error | Small steps |
| 6. Learn | Ask why | Try it yourself first |

## 3. A good question

```
Write a function windows(tokens, size, step).
It returns a list of lists.
Example: [1, 2, 3, 4, 5], size 2, step 2 gives [[1, 2], [3, 4], [5]].
If size or step is smaller than 1, raise a ValueError.
Python 3.14, only the standard library.
```

The example shows the difficult case: there is a rest.

## 4. The bug

```python
for start in range(0, len(tokens) - size + 1, step):  # only full windows
for start in range(0, len(tokens), step):  # also the rest
```

With 5 tokens, size 2 and step 2, the first line gives the starts 0 and 2. The last token is lost, and there is no error. Both lines are useful. The question is: what did you want?

## 5. The checklist

- [ ] Can I explain every line?
- [ ] Do my own tests pass, also for the edges?
- [ ] Do all the packages exist, and are they the right ones?
- [ ] Does it fit to my Python version and to the documentation of today?
- [ ] Did it change my tests, only to make them pass?
- [ ] Is there no secret and no private data in the chat?
- [ ] May I use an assistant here? Ask your university or your company.

## 6. Questions that make you better

- Why does this line work? Explain it with a small example.
- What are three edge cases for this function?
- Give me a hint, but not the solution.
- Here is my code. What would you do in a different way, and why?
- Ask me five questions about this topic, and check my answers.

## 7. In AI: mistakes that don't crash

`list(set(lines))` removes duplicates, but the order is luck. For strings, it can change from one start of the program to the next. `list(dict.fromkeys(lines))` keeps the first one of each, in the old order.

## 8. Common mistakes

| Mistake | Fix |
| --- | --- |
| A question without details | Input, output, an example |
| Code that you don't understand | Ask for an explanation, or don't use it |
| 500 new lines at once | One function, one test, one commit |
| You believe the tone | `uv run pytest` |

## 9. Your turn

1. Write four tests for a function that cuts a text into sentences.
2. Let an assistant write the function, and run your tests.
3. Find a text that it still gets wrong.

## 10. Check yourself

1. Why should you write the tests yourself?
2. What do you copy into the chat, if a test fails?
3. How can an invented package be dangerous?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. If the assistant misunderstood the task, its tests have the same mistake as its code. 2. The exact error message, and the test. 3. A bad person can upload a package with exactly this name.

## Read more

- [pytest documentation](https://docs.pytest.org/en/stable/)
- [GitHub: best practices for Copilot](https://docs.github.com/en/copilot/get-started/best-practices)
- [Claude Code: best practices](https://code.claude.com/docs/en/best-practices)
