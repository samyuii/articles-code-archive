"""Extra run, about 3 minutes: the challenge at 1,000,000 lines, and two linear fixes. Spoiler: try the challenge first."""
import timeit
from load_challenge import load

newest_first = load()
assert newest_first([f"line {i}" for i in range(5_000)]) == [f"line {i}" for i in range(5_000)][::-1]
lines = [f"line {i}" for i in range(1_000_000)]
t = timeit.timeit(lambda: newest_first(lines), number=1)
print(f"newest_first, 1,000,000 lines: {t:.1f} s (one run)")
for name, fix in [("lines[::-1]", lambda: lines[::-1]), ("list(reversed(lines))", lambda: list(reversed(lines)))]:
    t = min(timeit.repeat(fix, number=1, repeat=5))
    print(f"{name}, 1,000,000 lines: {t * 1000:.1f} ms")
small = lines[:20_000]
assert newest_first(small) == small[::-1] == list(reversed(small))
print("both fixes give the same result as newest_first")
