## 1. The question

A file says `cafÃ©`, and not `café`. What happened? Nothing is broken. Somebody read the bytes with the wrong table.

## 2. The six steps

| Step | What we learn | Example |
| --- | --- | --- |
| 1. Numbers | Unicode: one number for each character | `ord("A")` is 65 |
| 2. Bytes | UTF-8: from the number to 1 to 4 bytes | `text.encode("utf-8")` |
| 3. And back | From bytes to a string | `data.decode("utf-8")` |
| 4. Wrong table | Why strange signs appear | `data.decode("cp1252")` |
| 5. Two forms | The same letter in two ways | `unicodedata.normalize("NFC", text)` |
| 6. Emoji | One picture, many characters | `len` gives 3 |

## 3. Three words that people mix up

| Word | Meaning |
| --- | --- |
| Unicode | The big list: every character has one number |
| UTF-8 | A rule: how to write these numbers as bytes |
| Font | The pictures of the characters. If it has none, you see an empty box |

## 4. How many bytes?

| Character | Number | Bytes in UTF-8 |
| --- | --- | --- |
| A | 65 | 1 |
| é | 233 | 2 |
| Arabic letters | 1536 to 1791 | 2 |
| Chinese characters | most of them from 19968 on | 3 |
| Emoji | most of them from 127744 on | 4 |

## 5. Repair a text

```python
broken = "cafÃ©"
print(broken.encode("cp1252").decode("utf-8"))  # café
```

First back with the wrong table, then forward with the right one. This works only if no character was lost on the way. If you see the sign �, the old byte is gone, and you need the original file.

## 6. In AI: bytes and tokens

`byte_tokens.py` is a complete tokenizer with only 256 different tokens. It knows every text in the world, but the lists are long. Real tokenizers start with bytes, and then join pairs that appear often. If a language is rare in their data, they find fewer pairs. Then the same sentence needs more tokens. It costs more, and less text fits into the model.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `open("story.txt")` | `open("story.txt", encoding="utf-8")` |
| `errors="ignore"` | Find the right encoding. If you can't, use `"replace"`, then you can see the holes |
| "`len` counts bytes" | It counts characters. For bytes: `len(text.encode("utf-8"))` |
| Comparing texts from different places | First `normalize`, then compare |

## 8. Your turn

1. How many bytes does a character need, on average?
2. Repair `MÃ¼nchen`.
3. Compare two texts, no matter how the accents are written.

## 9. Check yourself

1. What is the difference between Unicode and UTF-8?
2. `encode` or `decode`: which one gives you a string?
3. Why can two texts look the same, and still not be equal?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. Unicode is the list of numbers, and UTF-8 is the rule for the bytes. 2. `decode`. 3. An accent can be a part of the letter, or a character of its own.

## Read more

- [Python: Unicode HOWTO](https://docs.python.org/3/howto/unicode.html)
- [unicodedata](https://docs.python.org/3/library/unicodedata.html)
- [Unicode: the current version](https://www.unicode.org/versions/latest/)
