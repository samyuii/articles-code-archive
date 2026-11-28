"""Extra run, about 5 minutes: photos_to_upload (list version) at 100 photos, then 16,000 to 128,000."""
import random, timeit
from backup import photos_to_upload, photos_to_upload_fast

def all_new(n):
    ids = [f"IMG_{i:07d}" for i in range(n)]
    random.shuffle(ids)
    return ids

ids = all_new(100)
t = min(timeit.repeat(lambda: photos_to_upload(ids), number=100, repeat=5)) / 100
print(f"100 photos: {t * 1e6:.0f} microseconds")
for n in [16_000, 32_000, 64_000, 128_000]:
    ids = all_new(n)
    t = min(timeit.repeat(lambda: photos_to_upload(ids), number=1, repeat=2))
    print(f"{n:>7,} photos: {t:6.2f} s  -> predicts {t * (1_000_000 / n) ** 2 / 3600:4.1f} hours at 1,000,000")
ids = all_new(1_000_000)
t = min(timeit.repeat(lambda: photos_to_upload_fast(ids), number=1, repeat=3))
print(f"set version, 1,000,000 photos: {t * 1000:.0f} ms")
