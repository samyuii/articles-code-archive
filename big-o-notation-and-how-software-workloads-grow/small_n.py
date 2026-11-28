"""On tiny inputs, the quadratic versions are not slow."""
import timeit
from meetings import has_clash, has_clash_sorted
from backup import photos_to_upload, photos_to_upload_fast

for n in [5, 10, 20, 50]:
    meetings = [(30 * i, 30 * i + 30) for i in range(n)]
    ids = [f"IMG_{i:07d}" for i in range(n)]
    runs = 20_000
    t = {f.__name__: min(timeit.repeat(lambda: f(data), number=runs, repeat=5)) / runs * 1e6
         for f, data in [(has_clash, meetings), (has_clash_sorted, meetings),
                         (photos_to_upload, ids), (photos_to_upload_fast, ids)]}
    print(f"{n:>3} items: " + ", ".join(f"{k} {v:.2f} us" for k, v in t.items()))
