import sys

d = {}
last = sys.getsizeof(d)
for i in range(100):
    d[i] = i
    if sys.getsizeof(d) != last:
        last = sys.getsizeof(d)
        print(f"key {len(d):>2} added: {last:>5} bytes")
