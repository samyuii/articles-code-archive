import timeit

def newest_first(log_lines):
    """Return the lines in reverse order, newest first."""
    result = []
    for line in log_lines:
        result.insert(0, line)
    return result

assert newest_first(["a", "b", "c"]) == ["c", "b", "a"]
for n in [50_000, 100_000, 200_000, 400_000]:
    lines = [f"line {i}" for i in range(n)]
    seconds = min(timeit.repeat(lambda: newest_first(lines), number=1, repeat=3))
    print(f"{n:>9,} lines: {seconds:.2f} s")
