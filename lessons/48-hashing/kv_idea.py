"""Why does a language model save its work? Run: uv run kv_idea.py"""


def tokens_to_process(new_tokens, cache):
    work = 0
    for length in range(1, new_tokens + 1):
        work += 1 if cache else length  # without a cache: the whole text again
    return work


for n in [10, 100, 1000]:
    print(n, tokens_to_process(n, cache=False), tokens_to_process(n, cache=True))
