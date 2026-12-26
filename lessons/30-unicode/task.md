# Lesson 30: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. `bytes_per_character(text)` returns the average number of bytes. | The bytes: `len(text.encode("utf-8"))`. The characters: `len(text)`. | `1.0` for `hello`, `2.0` for an Arabic word |
| 2. `repair(text)` repairs a text that was read with the wrong table. | First `encode` with `cp1252`, then `decode` with `utf-8`. | `München` for `MÃ¼nchen` |
| 3. `same(first, second)` compares two texts, no matter how the accents are written. | `unicodedata.normalize("NFC", text)` for both. | `True` for `"café"` and `"cafe\u0301"` |

## Harder, optional

4. Write your name in every language that you know. How many characters, and how many bytes? Which one is the cheapest for a byte tokenizer?
5. Cut the bytes of a word with accents in the middle of a letter, and decode them. What do you see with `errors="replace"`? What does this mean for a model that writes one byte after the other?
