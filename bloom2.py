import argparse, hashlib, math

class BloomFilter:
    def __init__(self, n=1000, fp_rate=0.01):
        self.m = int(-n * math.log(fp_rate) / (math.log(2)**2))
        self.k = int((self.m / n) * math.log(2))
        self.bits = [False] * self.m
        self.count = 0

    def _hashes(self, item):
        h1 = int(hashlib.md5(item.encode()).hexdigest(), 16)
        h2 = int(hashlib.sha256(item.encode()).hexdigest(), 16)
        return [(h1 + i * h2) % self.m for i in range(self.k)]

    def add(self, item):
        for h in self._hashes(item): self.bits[h] = True
        self.count += 1

    def check(self, item):
        return all(self.bits[h] for h in self._hashes(item))

    def stats(self):
        filled = sum(self.bits)
        return {"size": self.m, "hashes": self.k, "items": self.count,
                "fill": f"{filled/self.m*100:.1f}%",
                "est_fp": f"{(filled/self.m)**self.k*100:.4f}%"}

def main():
    p = argparse.ArgumentParser(description="Bloom filter")
    p.add_argument("--add", nargs="+")
    p.add_argument("--check", nargs="+")
    p.add_argument("-n", type=int, default=1000)
    p.add_argument("--fp-rate", type=float, default=0.01)
    p.add_argument("--demo", action="store_true")
    args = p.parse_args()
    bf = BloomFilter(args.n, args.fp_rate)
    if args.demo:
        words = ["apple", "banana", "cherry", "date", "elderberry"]
        for w in words: bf.add(w)
        tests = words + ["fig", "grape", "kiwi"]
        for t in tests: print(f"  {t}: {'probably yes' if bf.check(t) else 'definitely no'}")
        print(bf.stats())
    else:
        if args.add:
            for item in args.add: bf.add(item)
        if args.check:
            for item in args.check:
                print(f"{item}: {'maybe' if bf.check(item) else 'no'}")
        print(bf.stats())

if __name__ == "__main__":
    main()
