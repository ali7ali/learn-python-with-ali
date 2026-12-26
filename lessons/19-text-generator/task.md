# Lesson 19, Project 2: tasks

Start with your own version of `generate.py`. One possible answer for the first three tasks together is in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Take other training data: cities, animals, or your own list. | At least 50 words, in small letters, and without spaces. | Words that sound like your list |
| 2. Let every name start with a letter that you choose. | Start with `letter = "m"` and `name = "m"`. | Every name starts with `m` |
| 3. Keep only new names with 4 to 9 letters. | `while len(made) < 6:` and then an `if` before `append`. | Six good names |

## Harder, optional

4. Look back at two letters. The key is now a piece of two letters, and the start is `".."`. One way to do it is in `two_letters.py`. Are the names better? And are they still new?
5. Look into the counts with `look.py`. Which letter do most of your names start with?

## Checklist for your project

- [ ] It never stops in the middle, and it never runs forever
- [ ] You know how many of the names are new
- [ ] You compared it with pure luck
- [ ] Someone else laughed about one of your names
