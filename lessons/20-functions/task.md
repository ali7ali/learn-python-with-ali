# Lesson 20: tasks

Write one docstring for each function. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `to_fahrenheit(celsius)` | Times 9, divided by 5, plus 32. | `to_fahrenheit(20)` gives `68.0` |
| 2. `accuracy(predictions, targets)`: the share of correct predictions | Go through both lists with `zip`, and count the equal pairs. | 3 of 4 correct gives `0.75` |
| 3. `longest_word(text)` with a second function `words_of(text)` | `words_of` makes small letters and splits the text. | `attention` for "Attention is all you need" |

## Harder, optional

4. Take your guessing game from lesson 12, and split it into functions. Which jobs do you find?
5. Change the weights in `network.py`. Can you find weights so that `network(x)` gives `x` back for all positive numbers?
