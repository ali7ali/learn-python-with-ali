# Lesson 17: tasks

Start with `words = "the cat and the dog and the bird".split()`. The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. How many different words are in the text? | A set, and then its length. | `5` |
| 2. Which two words are the most common? | `Counter(words).most_common(2)` | `[('the', 3), ('and', 2)]` |
| 3. Group `cat`, `bird`, `dog` and `fish` by their length. | `groups = defaultdict(list)`. The key is `len(word)`. | `{3: ['cat', 'dog'], 4: ['bird', 'fish']}` |

## Harder, optional

4. Remove the duplicates from `words`, but keep the order of the first time. A set can't do that. But the keys of a dictionary are unique, and they keep their order: `dict.fromkeys(words)`.
5. Take a long text that you like. Which ten words are the most common? Do they tell you what the text is about?
