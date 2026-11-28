def find_word(words, target):
    """Position of target in the sorted list words, or None if it isn't there."""
    lo, hi = 0, len(words) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if words[mid] == target:
            return mid
        elif words[mid] < target:
            lo = mid + 1      # "higher": the target can only be after mid
        else:
            hi = mid - 1      # "lower": the target can only be before mid
    return None

words = ["apple", "banana", "cherry", "grape", "lemon", "mango", "peach", "plum"]
print(find_word(words, "peach"))
print(find_word(words, "kiwi"))
