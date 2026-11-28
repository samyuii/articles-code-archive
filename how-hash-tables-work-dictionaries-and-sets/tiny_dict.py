class TinyDict:
    """A toy hash table: a list of buckets, each a list of (key, value) pairs."""

    def __init__(self, n_buckets=8):
        self.buckets = [[] for _ in range(n_buckets)]

    def bucket_for(self, key):
        index = hash(key) % len(self.buckets)
        return self.buckets[index]

    def put(self, key, value):
        bucket = self.bucket_for(key)
        for i, (k, v) in enumerate(bucket):
            if k == key:                    # key already here: replace the value
                bucket[i] = (key, value)
                return
        bucket.append((key, value))         # new key: add it to the bucket

    def get(self, key):
        for k, v in self.bucket_for(key):
            if k == key:
                return v
        raise KeyError(key)
