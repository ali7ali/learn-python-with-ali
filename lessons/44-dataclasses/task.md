# Lesson 44: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. A dataclass `Book` with a title, and pages with the default 100. | Names without a default come first. | `Book(title='Python', pages=100) True` |
| 2. A frozen `Config` with `lr` and `optimizer`. The optimizer is an enum with `sgd` and `adam`. The lr must be positive. Save it as JSON, and read it back. | `asdict` and `json.dumps`. On the way back, turn the string into the enum: `Optimizer("adam")`. | `{"lr": 0.01, "optimizer": "adam"}` and `True` |
| 3. A protocol `Speaker`, and a function `talk(speakers)`. `Dog` and `Robot` have no common parent. | `def speak(self) -> str: ...` in the protocol. Check the file with mypy. | `woof beep` |

## Harder, optional

4. Add the property `head_size` to the `Config` of this lesson. Look at `experiments.py`.
5. What does `@dataclass(slots=True)` change? Try to add a new attribute to such an object.
