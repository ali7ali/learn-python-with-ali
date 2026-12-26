# Lesson 12, Project 1: tasks

Start with your own version of `guess.py`. One possible answer for the first three tasks together is in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Let the player choose the biggest number. | `int(input(...))` | The first question is the middle of your range |
| 2. Accept the short answers `y`, `h` and `l`. | Three conditions change. | The game works with one letter |
| 3. Show the number of the guess in every question. | An f-string. | `Guess 1: is it 50?` |

## Harder, optional

4. Turn the game around. The computer takes a number with `random.randint(1, 100)`, and you guess. After every guess, it says higher or lower.
5. How many guesses does the computer need for 1 to 1,000,000? Guess first, then change `check.py`, and test only some of the numbers with a big step in `range`.

## Checklist for your project

- [ ] It works for 1 and for 100
- [ ] It survives a word that makes no sense
- [ ] It ends when the player gives wrong answers
- [ ] Someone else played it, and understood it without your help
