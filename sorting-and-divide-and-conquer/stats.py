"""Reproduces the counts and timings quoted in the article (values vary a little per run)."""
import math, random, statistics, sys, timeit
sys.setrecursionlimit(10_000)   # only so the slow cases below can finish
from sorts import insertion_sort, merge_sort, merge
import importlib.util
def load(path):
    spec = importlib.util.spec_from_file_location(path[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.quick_sort
qf, qr = load("quick_sort_first.py"), load("quick_sort_random.py")

class Paper:
    comparisons = 0
    def __init__(self, n): self.number = n
    def __lt__(self, o): Paper.comparisons += 1; return self.number < o.number
    def __le__(self, o): Paper.comparisons += 1; return self.number <= o.number
def count(sort, nums):
    Paper.comparisons = 0
    out = sort([Paper(n) for n in nums])
    assert [p.number for p in out] == sorted(nums)
    return Paper.comparisons

print(f"log2(1000!) = {math.lgamma(1001) / math.log(2):.1f}; 1000! has {len(str(math.factorial(1000)))} digits")
print("8 papers: merge_sort", count(merge_sort, [41, 17, 63, 8, 25, 90, 34, 52]),
      "comparisons; merge of 4+4:", count(lambda p: merge(p[:4], p[4:]), [3, 8, 12, 20, 5, 6, 15, 30]))
runs = {"insertion_sort": [], "merge_sort": [], "sorted": [], "quick_sort first pivot": []}
for _ in range(200):
    nums = random.sample(range(100_000, 1_000_000), 1_000)
    for name, f in zip(runs, (insertion_sort, merge_sort, sorted, qf)):
        runs[name].append(count(f, nums))
for name, v in runs.items():
    print(f"{name:>24}, 1,000 shuffled, 200 runs: min {min(v):,}  median {statistics.median(v):,}  max {max(v):,}")
print("insertion_sort on 500 shuffled (median of 50):",
      statistics.median(count(insertion_sort, random.sample(range(10**6), 500)) for _ in range(50)))
print("quick_sort first pivot, 900 in order:", f"{count(qf, list(range(900))):,}")
print("quick_sort first pivot, 1,000 pass/fail:", f"{count(qf, [random.randint(0, 1) for _ in range(1000)]):,}")
print("sorted, 1,000 reversed:", count(sorted, list(range(1000, 0, -1))))
late = list(range(1000)) + random.sample(range(1000, 2000), 20)
print("1,000 in order + 20 random at end: sorted", count(sorted, late), " merge_sort", count(merge_sort, late))
print("challenge 3 worst-case bound: 4*249 + 2*499 + 999 =", 4 * 249 + 2 * 499 + 999)
big = random.sample(range(10**7), 10**6)
print(f"1e6 numbers: merge_sort {min(timeit.repeat(lambda: merge_sort(big), number=1, repeat=3)):.2f} s,"
      f" sorted {min(timeit.repeat(lambda: sorted(big), number=1, repeat=3)):.2f} s")
qr(list(range(100_000))); qr([7] * 100_000); print("random-pivot quick_sort: 100,000 sorted and 100,000 equal OK")
