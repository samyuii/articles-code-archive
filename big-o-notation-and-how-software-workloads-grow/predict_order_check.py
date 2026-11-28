"""Extra run, about 1 minute: has_clash at 20,000 meetings, shuffled vs in creation order (memory-order effect)."""
import random, timeit
from meetings import has_clash

for shuffle in [False, True]:
    meetings = [(30 * i, 30 * i + 30) for i in range(20_000)]
    if shuffle:
        random.shuffle(meetings)
    t = min(timeit.repeat(lambda: has_clash(meetings), number=1, repeat=2))
    print(f"20,000 meetings, {'shuffled' if shuffle else 'in creation order'}: {t:.1f} s")
