import random, timeit
from meetings import has_clash, has_clash_sorted
from backup import photos_to_upload, photos_to_upload_fast

def no_clashes(n):   # n back-to-back half-hour meetings, shuffled
    meetings = [(30 * i, 30 * i + 30) for i in range(n)]
    random.shuffle(meetings)
    return meetings

def all_new(n):      # n different photo IDs, shuffled
    ids = [f"IMG_{i:07d}" for i in range(n)]
    random.shuffle(ids)
    return ids

small, big = [1_000, 2_000, 4_000], [50_000, 100_000, 200_000]
for check, make, sizes in [(has_clash, no_clashes, small), (photos_to_upload, all_new, small),
                           (has_clash_sorted, no_clashes, big), (photos_to_upload_fast, all_new, big)]:
    print(check.__name__)
    previous = None
    for n in sizes:
        data = make(n)
        seconds = min(timeit.repeat(lambda: check(data), number=1, repeat=5))
        ratio = f"  x{seconds / previous:.1f}" if previous else ""
        print(f"  {n:>7,} items: {seconds * 1000:7.1f} ms{ratio}")
        previous = seconds
