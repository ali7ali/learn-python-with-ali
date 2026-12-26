# Lesson 42: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. A class `Score` with `right` and `total`. The accuracy is a property. | Don't save the accuracy. Calculate it. | `0.9` after `score.right = 9`, with a total of 10 |
| 2. A class `Settings` with `dropout`. It must be at least 0 and below 1. | A property and a setter. Save it in `self._dropout`. | `dropout must be at least 0 and below 1, not 50`, and the old value `0.1` |
| 3. A class `Locked`: after `config.locked = True`, every change is an error. | In `__setattr__`, look into `vars(self)` for `locked`. Save with `object.__setattr__`. | `locked: lr can't change`, and the old value `0.1` |

## Harder, optional

4. Extend `mini_module.py`: a module inside a module should be found too.
5. What does `functools.cached_property` do? When is it better than a property, and when is it dangerous?
