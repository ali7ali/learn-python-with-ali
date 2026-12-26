"""Lesson 46: answers to the tasks. Try first."""

# Task 1: name the growth
print("a: O(n), b: O(n²), c: O(1), d: O(log n)")


# Task 2: a pair with the right sum, in O(n)
def has_pair(numbers, target):
    seen = set()
    for number in numbers:
        if target - number in seen:
            return True
        seen.add(number)
    return False


print(has_pair([2, 7, 11, 15], 9), has_pair([2, 7, 11, 15], 10))


# Task 3: words that are in both texts, in O(n)
def common_words(first, second):
    known = set(first)
    return [word for word in second if word in known]


print(common_words("the cat sat".split(), "a cat ran".split()))
