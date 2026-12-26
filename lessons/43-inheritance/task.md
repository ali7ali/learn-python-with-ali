# Lesson 43: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. A class `Animal` with a name and `speak()`. A child `Dog` with an age, which adds " woof". | `super().__init__(name)`, and `super().speak() + " woof"`. | `Rex says ... woof` |
| 2. An abstract class `Activation` with `__call__`, and two children: `ReLU` and `Sigmoid`. | ReLU is `max(0, x)`. Sigmoid is `1 / (1 + math.exp(-x))`. | For -2 and 0: `ReLU 0 0`, `Sigmoid 0.12 0.5` |
| 3. A class `History` with `add(loss)` and `best()`. Should it be a list, or have a list? | What could go wrong, if everybody can call `history.clear()`? | `0.4` for 0.9, 0.4 and 0.6 |

## Harder, optional

4. Add a class `Tanh` to task 2. Did you have to change any other line?
5. Give `Module` in `network.py` a method that counts the layers. Which class should have it?
