"""Every function in the article against a simple, obviously correct reference."""
import random
from playlist import total_seconds
from playlist_recursive import total_recursive
from meetings import has_clash, has_clash_sorted
from backup import photos_to_upload, photos_to_upload_fast
from load_challenge import load
newest_first = load()

def clash_reference(meetings):      # straight from the definition, every ordered pair
    return any(a != b and max(s1, s2) < min(e1, e2)
               for a, (s1, e1) in enumerate(meetings) for b, (s2, e2) in enumerate(meetings))

def unique_reference(ids):
    return list(dict.fromkeys(ids))

random.seed(2026_11_27)
checks = cases = 0
edge_meetings = [[], [(540, 600)], [(540, 600), (600, 660)], [(540, 600), (540, 600)],
                 [(540, 700), (560, 580)], [(600, 660), (540, 600)], [(540, 600), (599, 601)]]
random_meetings = []
for _ in range(20_000):
    n = random.randint(0, 12)
    m = []
    for _ in range(n):
        s = random.randint(0, 200)
        m.append((s, s + random.randint(1, 40)))   # every meeting lasts at least a minute
    random_meetings.append(m)
for m in edge_meetings + random_meetings:
    want = clash_reference(m)
    assert has_clash(m) == want, m
    assert has_clash_sorted(m) == want, m
    cases += 1; checks += 2

edge_ids = [[], ["a"], ["a", "a"], ["a", "A"], ["b", "a", "b", "a"]]
random_ids = [[random.choice("abcdefghij") for _ in range(random.randint(0, 30))] for _ in range(20_000)]
for ids in edge_ids + random_ids:
    want = unique_reference(ids)
    assert photos_to_upload(ids) == want and photos_to_upload_fast(ids) == want, ids
    assert newest_first(ids) == ids[::-1]
    cases += 1; checks += 3

for lengths in [[], [7], [0, 0]] + [[random.randint(0, 600) for _ in range(random.randint(0, 200))] for _ in range(5_000)]:
    assert total_seconds(lengths) == sum(lengths) == total_recursive(lengths)
    cases += 1; checks += 2

print(f"{cases:,} inputs, {checks:,} checks against reference implementations, 0 failures")
