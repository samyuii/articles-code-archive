import random
from tiny_dict import TinyDict
from growing_dict import GrowingDict

random.seed(1)
ids = random.sample(range(10**9), 10_000)     # 10,000 different numbers

for table in [TinyDict(), GrowingDict()]:
    for n in ids:
        table.put(n, "seen")
    lengths = [len(bucket) for bucket in table.buckets]
    print(f"{type(table).__name__}: {len(lengths):,} buckets, "
          f"longest {max(lengths):,}, average {len(ids) / len(lengths):,.1f}")
