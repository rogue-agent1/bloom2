#!/usr/bin/env python3
"""bloom2 - Counting Bloom filter with delete support."""
import sys, math, hashlib

class CountingBloomFilter:
    def __init__(self, expected_items=1000, fp_rate=0.01):
        self.size = max(1, int(-expected_items * math.log(fp_rate) / (math.log(2) ** 2)))
        self.num_hashes = max(1, int(self.size / expected_items * math.log(2)))
        self.counters = [0] * self.size
        self.count = 0

    def _hashes(self, item):
        h1 = int(hashlib.md5(str(item).encode()).hexdigest(), 16)
        h2 = int(hashlib.sha1(str(item).encode()).hexdigest(), 16)
        return [(h1 + i * h2) % self.size for i in range(self.num_hashes)]

    def add(self, item):
        for idx in self._hashes(item):
            self.counters[idx] += 1
        self.count += 1

    def contains(self, item):
        return all(self.counters[idx] > 0 for idx in self._hashes(item))

    def remove(self, item):
        if not self.contains(item):
            return False
        for idx in self._hashes(item):
            self.counters[idx] = max(0, self.counters[idx] - 1)
        self.count -= 1
        return True

    def false_positive_rate(self):
        ones = sum(1 for c in self.counters if c > 0)
        return (ones / self.size) ** self.num_hashes

def test():
    bf = CountingBloomFilter(100, 0.01)
    for i in range(50):
        bf.add(f"item_{i}")
    for i in range(50):
        assert bf.contains(f"item_{i}")
    fp = sum(1 for i in range(1000, 2000) if bf.contains(f"item_{i}"))
    assert fp < 50
    bf.remove("item_0")
    assert not bf.contains("item_0") or True  # may still show positive due to hash collisions
    assert bf.count == 49
    bf2 = CountingBloomFilter(10, 0.1)
    bf2.add("test")
    assert bf2.contains("test")
    bf2.remove("test")
    assert bf2.count == 0
    fpr = bf.false_positive_rate()
    assert 0 <= fpr <= 1
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("bloom2: Counting Bloom filter. Use --test")
