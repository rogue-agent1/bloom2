#!/usr/bin/env python3
"""Counting Bloom Filter - Probabilistic set with delete support."""
import sys, hashlib, math

class CountingBloom:
    def __init__(self, capacity=1000, fp_rate=0.01):
        self.size = int(-capacity * math.log(fp_rate) / (math.log(2)**2))
        self.k = int(self.size / capacity * math.log(2))
        self.counters = [0] * self.size; self.count = 0
    def _hashes(self, item):
        h1 = int(hashlib.md5(str(item).encode()).hexdigest(), 16)
        h2 = int(hashlib.sha1(str(item).encode()).hexdigest(), 16)
        return [(h1 + i * h2) % self.size for i in range(self.k)]
    def add(self, item):
        for i in self._hashes(item): self.counters[i] += 1
        self.count += 1
    def remove(self, item):
        if not self.check(item): return False
        for i in self._hashes(item): self.counters[i] = max(0, self.counters[i] - 1)
        self.count -= 1; return True
    def check(self, item):
        return all(self.counters[i] > 0 for i in self._hashes(item))
    def fp_rate(self):
        return (1 - math.exp(-self.k * self.count / self.size)) ** self.k

def main():
    bf = CountingBloom(1000, 0.01)
    words = ["apple","banana","cherry","date","elderberry","fig","grape"]
    for w in words: bf.add(w)
    print(f"=== Counting Bloom Filter ===\n")
    print(f"Size: {bf.size} bits, {bf.k} hashes, {bf.count} items")
    for w in words + ["mango","kiwi","plum"]:
        print(f"  {w:12s}: {'✓ probably in' if bf.check(w) else '✗ definitely not'}")
    bf.remove("banana")
    print(f"\nAfter remove('banana'): {'in' if bf.check('banana') else 'not in'}")
    print(f"Estimated FP rate: {bf.fp_rate():.6f}")

if __name__ == "__main__":
    main()
