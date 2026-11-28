import random
from sorts import insertion_sort, merge_sort

class Paper:
    """A student number that counts every comparison made with it."""
    comparisons = 0

    def __init__(self, number):
        self.number = number

    def __lt__(self, other):
        Paper.comparisons += 1
        return self.number < other.number

    def __le__(self, other):
        Paper.comparisons += 1
        return self.number <= other.number

def count(sort, numbers):
    Paper.comparisons = 0
    sort([Paper(n) for n in numbers])
    return Paper.comparisons

numbers = random.sample(range(100_000, 1_000_000), 1_000)
for sort in (insertion_sort, merge_sort, sorted):
    print(f"{sort.__name__:>14}: {count(sort, numbers):>7,} comparisons")
print(f"sorted, pile already in order: {count(sorted, sorted(numbers)):,}")
