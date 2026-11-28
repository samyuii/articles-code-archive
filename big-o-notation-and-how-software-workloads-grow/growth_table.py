"""Steps for each growth class, and a rough time at a measured step rate."""
import math, timeit
from meetings import has_clash

meetings = [(30 * i, 30 * i + 30) for i in range(2_000)]
seconds = min(timeit.repeat(lambda: has_clash(meetings), number=1, repeat=5))
rate = (2_000 * 1_999 // 2) / seconds
print(f"meeting pairs loop: about {rate / 1e6:.1f} million pairs per second")
RATE = 20e6   # the article rounds the measured rate to 20 million steps a second
print(f"table below uses {RATE / 1e6:.0f} million steps per second\n")

def human(s):
    for unit, size in [("years", 365 * 86400), ("days", 86400), ("hours", 3600), ("minutes", 60), ("seconds", 1)]:
        if s >= size:
            return f"{s / size:,.1f} {unit}"
    return f"{s * 1000:.3g} ms"

for n in [1_000, 1_000_000, 1_000_000_000]:
    rows = {"log2 n": math.log2(n), "n": n, "n log2 n": n * math.log2(n), "n squared": n * n}
    print(f"n = {n:,}")
    for name, steps in rows.items():
        print(f"  {name:>10}: {steps:>28,.0f} steps  ~ {human(steps / RATE)}")
