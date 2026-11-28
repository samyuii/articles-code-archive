import timeit

class Key:
    def __init__(self, n):
        self.n = n

    def __eq__(self, other):
        return self.n == other.n

    def __hash__(self):
        return hash(self.n)

class BadKey(Key):
    def __hash__(self):
        return 42                    # every BadKey gets the same hash

for cls in [Key, BadKey]:
    print(cls.__name__)
    previous = None
    for n in [1_000, 2_000, 4_000]:
        keys = [cls(i) for i in range(n)]
        seconds = min(timeit.repeat(lambda: {k: True for k in keys}, number=1, repeat=5))
        ratio = f"  x{seconds / previous:.1f}" if previous else ""
        print(f"  {n:>5,} keys: {seconds * 1000:8.2f} ms{ratio}")
        previous = seconds
