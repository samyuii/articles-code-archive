"""Checks TinyDict and GrowingDict against Python's own dict on random operations."""
import random
from tiny_dict import TinyDict
from growing_dict import GrowingDict

def random_key(rng):
    kind = rng.randrange(4)
    if kind == 0:
        return rng.randrange(-50, 50)                 # small ints, negatives, collisions
    if kind == 1:
        return rng.choice(["mint", "sage", "basil", "", "thyme"])
    if kind == 2:
        return (rng.randrange(5), rng.randrange(5))   # tuples, like grid cells
    return rng.randrange(10**12)

def check(make, trials=300, ops=400, seed=0):
    rng = random.Random(seed)
    n_ops = 0
    for _ in range(trials):
        table, real = make(rng), {}
        for _ in range(rng.randrange(ops)):
            key = random_key(rng)
            if rng.random() < 0.6:
                value = rng.random()
                table.put(key, value); real[key] = value
            else:
                try:
                    got = table.get(key)
                except KeyError:
                    got = KeyError
                assert got == real.get(key, KeyError), (key, got)
            n_ops += 1
            if isinstance(table, GrowingDict):
                assert table.count == len(real)
                assert table.count <= len(table.buckets)          # load factor at most 1
        stored = sorted(map(repr, (p for b in table.buckets for p in b)))
        assert stored == sorted(map(repr, real.items())), "contents differ"
    return n_ops

def edge_cases():
    for cls in (TinyDict, GrowingDict):
        t = cls()
        try:
            t.get("missing"); raise AssertionError("empty get should raise")
        except KeyError:
            pass
        t.put(1, "a"); assert t.get(1) == "a"                       # one item
        t.put(1, "b"); assert t.get(1) == "b"                       # overwrite, no duplicate
        assert sum(len(b) for b in t.buckets) == 1
        t.put(True, "c"); assert t.get(1) == "c"                    # 1 == True: same key
        t.put(1.0, "d"); assert t.get(True) == "d"
        assert sum(len(b) for b in t.buckets) == 1
        try:
            t.put([2, 5], 31); raise AssertionError("list key should raise")
        except TypeError as e:
            assert str(e) == "unhashable type: 'list'", e
        one = cls(1)                                                # one bucket: all collide
        for i in range(30):
            one.put(i, i)
        assert all(one.get(i) == i for i in range(30))
    g = GrowingDict()
    for i in range(9):
        g.put(i, i)
    assert len(g.buckets) == 16 and g.count == 9                    # grew once, at the 9th key
    return "edge cases passed"

n1 = check(lambda rng: TinyDict(rng.choice([1, 2, 3, 8, 64])))
n2 = check(lambda rng: GrowingDict(rng.choice([1, 2, 8])), seed=1)
print(f"TinyDict: {n1:,} random operations matched dict")
print(f"GrowingDict: {n2:,} random operations matched dict")
print(edge_cases())
