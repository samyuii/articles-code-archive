"""Cost per photo of photos_to_upload_fast as the list grows (memory effects)."""
import random, timeit
from backup import photos_to_upload_fast

for n in [10_000, 100_000, 400_000, 1_600_000]:
    ids = [f"IMG_{i:07d}" for i in range(n)]
    random.shuffle(ids)
    t = min(timeit.repeat(lambda: photos_to_upload_fast(ids), number=1, repeat=7))
    print(f"{n:>9,} photos: {t * 1000:7.1f} ms, {t / n * 1e9:4.0f} ns per photo")
