from tiny_dict import TinyDict

class GrowingDict(TinyDict):
    """TinyDict that doubles its buckets once keys outnumber buckets."""

    def __init__(self, n_buckets=8):
        super().__init__(n_buckets)
        self.count = 0

    def put(self, key, value):
        before = len(self.bucket_for(key))
        super().put(key, value)
        if len(self.bucket_for(key)) > before:      # a new key was added
            self.count += 1
            if self.count > len(self.buckets):      # load factor above 1
                self.grow()

    def grow(self):
        pairs = [pair for bucket in self.buckets for pair in bucket]
        self.buckets = [[] for _ in range(2 * len(self.buckets))]
        for key, value in pairs:
            super().put(key, value)                 # file each key again
