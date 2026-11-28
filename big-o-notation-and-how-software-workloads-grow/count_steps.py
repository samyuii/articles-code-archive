"""Count the steps the article counts by hand, by instrumenting the real functions."""
from meetings import has_clash
from backup import photos_to_upload
from playlist_recursive import total_recursive

class CountingList(list):
    """A list that counts index reads and the items copied by slices."""
    reads = copied = 0
    def __getitem__(self, key):
        if isinstance(key, slice):
            part = CountingList(list.__getitem__(self, key))
            CountingList.copied += len(part)
            return part
        CountingList.reads += 1
        return list.__getitem__(self, key)

class PhotoId(str):
    """A string that counts how often it is compared for equality."""
    eq = 0
    def __eq__(self, other):
        PhotoId.eq += 1
        return str.__eq__(self, other)
    __hash__ = str.__hash__

for n in [8, 16, 1_000, 2_000]:
    CountingList.reads = 0
    assert not has_clash(CountingList((30 * i, 30 * i + 30) for i in range(n)))
    pairs = CountingList.reads // 2          # meetings[i] and meetings[j]: two reads per pair

    PhotoId.eq = 0
    ids = [PhotoId(f"IMG_{i:07d}") for i in range(n)]
    assert photos_to_upload(ids) == ids
    list_in = PhotoId.eq

    copies = None
    if n < 900:                              # Python's recursion limit (1,000 by default)
        CountingList.copied = 0
        assert total_recursive(CountingList(range(n))) == sum(range(n))
        copies = CountingList.copied
    assert pairs == list_in == n * (n - 1) // 2 and copies in (None, pairs)
    print(f"n = {n:>5,}: pairs compared {pairs:>9,}; list 'in' comparisons {list_in:>9,}; items copied by slices {copies}")
print("playlist loop: 8 songs -> 8 additions, 16 songs -> 16 (one '+=' per song)")
