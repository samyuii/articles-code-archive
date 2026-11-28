# CONTAINS A BUG: find it before you run anything.
def find_word(words, target):
    lo, hi = 0, len(words) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if words[mid] == target:
            return mid
        elif words[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return None

words = ["apple", "banana", "cherry", "grape", "lemon", "mango", "peach", "plum"]
print(find_word(words, "mango"), find_word(words, "peach"), find_word(words, "kiwi"))
