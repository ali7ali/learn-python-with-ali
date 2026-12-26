"""In attention, every token looks at every token. Run: uv run attention.py"""


def attention_pairs(tokens):
    pairs = 0
    for _ in tokens:  # this token asks ...
        for _ in tokens:  # ... and looks at this one
            pairs += 1
    return pairs


print(attention_pairs("the cat sat".split()))

for n in [1_000, 2_000, 100_000]:
    print(f"{n:>7,} tokens: {n * n:>14,} pairs")
