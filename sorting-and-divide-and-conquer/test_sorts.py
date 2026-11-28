"""Tests every sort in the article against Python's sorted() on random and edge-case input.

Run: python3 -W error test_sorts.py
"""
import random, sys
import importlib.util

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

sorts = load("sorts.py", "sorts")
qfirst = load("quick_sort_first.py", "qfirst").quick_sort
qrandom = load("quick_sort_random.py", "qrandom").quick_sort
SORTS = {"insertion_sort": sorts.insertion_sort, "merge_sort": sorts.merge_sort,
         "quick_sort (first pivot)": qfirst, "quick_sort (random pivot)": qrandom}

class Rec:
    """Compares by key only, remembers its original position, so ties can be checked."""
    def __init__(self, key, pos): self.key, self.pos = key, pos
    def __lt__(self, o): return self.key < o.key
    def __le__(self, o): return self.key <= o.key

def cases(rng):
    yield []; yield [1]; yield [2, 1]; yield [1, 1]; yield [5] * 50
    yield list(range(300)); yield list(range(300, 0, -1))
    for _ in range(3000):
        n = rng.randint(0, 60)
        hi = rng.choice([1, 3, 10, 1000])
        yield [rng.randint(0, hi) for _ in range(n)]

rng = random.Random(2026)
counts = {}
for name, sort in SORTS.items():
    n_cases = 0
    for data in cases(rng):
        original = list(data)
        out = sort(list(data))
        assert out == sorted(original), (name, original, out)
        recs = [Rec(k, i) for i, k in enumerate(original)]
        out = sort(recs)
        assert [(r.key, r.pos) for r in out] == sorted((r.key, r.pos) for r in recs), (name, "not stable", original)
        n_cases += 1
    counts[name] = n_cases

# merge(): stated behaviour of the merge step itself
assert sorts.merge([3, 8, 12, 20], [5, 6, 15, 30]) == [3, 5, 6, 8, 12, 15, 20, 30]
assert sorts.merge([], [1, 2]) == [1, 2] and sorts.merge([1, 2], []) == [1, 2]
# With < instead of <=, the merge is still correct but no longer stable.
with open("merge.py") as f:
    src = f.read().replace("left[i] <= right[j]", "left[i] < right[j]")
ns = {}; exec(src, ns)
a, b = [Rec(72, 0)], [Rec(72, 1)]
assert [r.pos for r in ns["merge"](a, b)] == [1, 0]
assert [r.pos for r in sorts.merge(a, b)] == [0, 1]

# Naive quicksort: sorted input of 1,000 overflows the default recursion limit; 999 doesn't (Python 3.13).
assert sys.getrecursionlimit() == 1000
qfirst(list(range(999)))
try:
    qfirst(list(range(1000))); raise SystemExit("expected RecursionError")
except RecursionError:
    pass
qrandom(list(range(100_000)))   # random pivot copes with sorted input
qrandom([7] * 100_000)          # and with every key equal

for name, n in counts.items():
    print(f"{name}: {n} cases matched sorted() and kept ties in order")
print("merge() checks, '<' instability check and recursion checks passed")
