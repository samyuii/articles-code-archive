from bisect import bisect_left

def starting_with(words, prefix):
    """All words in the sorted list words that start with prefix."""
    start = bisect_left(words, prefix)
    after = prefix[:-1] + chr(ord(prefix[-1]) + 1)   # "pe" becomes "pf"
    end = bisect_left(words, after)
    return words[start:end]

words = ["apple", "banana", "cherry", "grape", "lemon", "mango", "peach", "plum"]
print(bisect_left(words, "kiwi"))
print(starting_with(words, "p"))
print(starting_with(words, "pe"))
print(starting_with(words, "x"))
