# Lesson 39: tasks

Work in this folder. The answers are in `answers.md`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. Make a folder `my_texts` with two or three text files, and run the tool. Read the result. What did it miss? | Paragraphs need an empty line between them. | Your own numbers, and `out/train.jsonl` |
| 2. Add an option `--min-words`. | `paragraphs` already has the argument `min_words`. The number must travel from `main` through `build`. | With `--min-words 11`, fewer paragraphs than before |
| 3. Replace links with `<LINK>`. Write the test first, and see it fail. | A pattern like the one for email addresses: `https?://\S+` | `See <LINK>` |

## Harder, optional

4. Put the project on GitHub, with a good README: what does it do, and how do you start it?
5. Find texts that are almost the same: compare the sets of words of two texts. What is a good border? And why is this slow for a million texts?
