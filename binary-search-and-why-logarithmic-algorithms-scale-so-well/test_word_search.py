"""Randomized and edge-case tests for every algorithm listing in the C2 article."""
import bisect
import random
import string
import sys

sys.path.insert(0, ".")
src = open("word_search.py").read().split("\nwords =")[0]
ns = {}
exec(src, ns)
find_word = ns["find_word"]
ns2 = {}
exec(open("autocomplete.py").read().split("\nwords =")[0], ns2)
starting_with = ns2["starting_with"]
ns3 = {}
exec(open("most_guesses.py").read().split("\nfor n in")[0], ns3)
most_guesses = ns3["most_guesses"]
ns4 = {}
exec(open("challenge_bug.py").read().split("\nwords =")[0], ns4)
buggy = ns4["find_word"]

random.seed(2026)
checks = 0

def find_word_lo(words, target):
    """Same loop as find_word, returning lo when the target is missing."""
    lo, hi = 0, len(words) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if words[mid] == target:
            return mid
        elif words[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return lo

def rand_word():
    return "".join(random.choice("abcp") for _ in range(random.randint(1, 4)))

# 1. find_word against a plain scan: empty, one item, duplicates, random lists.
cases = [[], ["apple"], ["a", "a", "a"], ["apple", "banana", "cherry", "grape", "lemon", "mango", "peach", "plum"]]
cases += [sorted(rand_word() for _ in range(random.randint(0, 30))) for _ in range(20000)]
for words in cases:
    probes = set(words) | {rand_word() for _ in range(5)} | {"", "zzzz"}
    for t in probes:
        got = find_word(words, t)
        if t in words:
            assert got is not None and words[got] == t, (words, t, got)
        else:
            assert got is None, (words, t, got)
        checks += 1
        # When the target is missing, lo is where it would be inserted.
        if t not in words:
            assert find_word_lo(words, t) == bisect.bisect_left(words, t), (words, t)
            checks += 1
        # starting_with against a plain filter (skip the empty prefix).
        if t:
            assert starting_with(words, t) == [w for w in words if w.startswith(t)], (words, t)
            checks += 1
print(f"find_word, lo-as-insertion-point and starting_with: {checks} checks passed")

# 2. most_guesses(n) equals the worst case of actually playing every secret.
def play(secret, n):
    low, high, guesses = 1, n, 0
    while True:
        guess = (low + high) // 2
        guesses += 1
        if guess < secret:
            low = guess + 1
        elif guess > secret:
            high = guess - 1
        else:
            return guesses

for n in range(1, 3001):
    assert max(play(s, n) for s in range(1, n + 1)) == most_guesses(n), n
print("most_guesses matches real play for every n from 1 to 3,000 (all secrets)")
worst = max(play(s, 1_000_000) for s in range(1, 1_000_001))
print(f"1 to 1,000,000, every secret played: worst case {worst} guesses")
assert worst == 20 and most_guesses(1_000_000) == 20
assert play(13, 16) == 4

# 3. The challenge's bug: fails on a one-item list; the fix (lo <= hi) is find_word itself.
assert buggy(["apple"], "apple") is None
misses = [w for w in cases[3] if buggy(cases[3], w) is None]
print("challenge version misses these words that are in the list:", misses)

# 4. "lo = mid" instead of "lo = mid + 1" never finishes (step cap only for the test).
def stuck(words, target, cap=1000):
    lo, hi, steps = 0, len(words) - 1, 0
    while lo <= hi and steps < cap:
        mid = (lo + hi) // 2
        if words[mid] == target:
            return "found"
        elif words[mid] < target:
            lo = mid
        else:
            hi = mid - 1
        steps += 1
    return "stuck" if steps == cap else "ended"
print("lo = mid, searching 'zebra':", stuck(cases[3], "zebra"))
assert stuck(cases[3], "zebra") == "stuck"
print("all tests passed")
