"""The article's 'predict at 10 times the data' example, against real runs."""
import random, timeit
from meetings import has_clash, has_clash_sorted

def best(check, n, repeat):
    meetings = [(30 * i, 30 * i + 30) for i in range(n)]
    random.shuffle(meetings)
    return min(timeit.repeat(lambda: check(meetings), number=1, repeat=repeat))

small, big = best(has_clash, 2_000, 5), best(has_clash, 20_000, 2)
print(f"has_clash: 2,000 -> {small*1000:.0f} ms; predicted 20,000 -> {small*100:.1f} s; measured {big:.1f} s")
small, big = best(has_clash_sorted, 20_000, 5), best(has_clash_sorted, 200_000, 3)
print(f"has_clash_sorted: 20,000 -> {small*1000:.1f} ms; 200,000 measured {big*1000:.0f} ms")
