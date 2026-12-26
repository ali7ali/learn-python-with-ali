# Lesson 48: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `group_by_letters(words)`: words with the same letters go into one group. | Sort the letters of a word. cat and act give the same result. But it's a list, so what do you need to use it as a key? | `[['cat', 'act'], ['dog', 'god'], ['bird']]` |
| 2. You climb stairs, and with each step you take 1 or 2 of them. In how many ways can you climb 4 stairs? And 50? | The last step was 1 or 2. So add two smaller answers. Then add `@cache`. | `5 20365011074` |
| 3. `which_coins(coins, amount)`: return the coins, and not only how many. | Save a list of coins for every amount. `min(options, key=len)` finds the shortest one. | `[3, 3]` |

## Harder, optional

4. Run `new_every_time.py` two times. Which line changes?
5. Our `SmallDict` always has 8 boxes. Put 1,000 words into it, and measure how long one search takes. Then add a method that doubles the boxes when it gets too full.
