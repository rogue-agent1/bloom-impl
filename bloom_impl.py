#!/usr/bin/env python3
"""bloom_impl - Bloom filter implementation."""
import sys, math, hashlib
class BloomFilter:
    def __init__(self, n, fp_rate=0.01):
        self.m = int(-n * math.log(fp_rate) / (math.log(2)**2))
        self.k = int(self.m / n * math.log(2))
        self.bits = [False] * self.m; self.count = 0
    def _hashes(self, item):
        for i in range(self.k):
            h = hashlib.md5(f"{item}:{i}".encode()).hexdigest()
            yield int(h, 16) % self.m
    def add(self, item):
        for h in self._hashes(item): self.bits[h] = True
        self.count += 1
    def check(self, item):
        return all(self.bits[h] for h in self._hashes(item))
    def fp_rate(self): return (1 - math.exp(-self.k * self.count / self.m)) ** self.k
if __name__ == "__main__":
    if len(sys.argv) < 2: print("Usage: bloom_impl <add|check|demo> ..."); sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "demo":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
        bf = BloomFilter(n)
        for i in range(n): bf.add(f"item_{i}")
        fp = sum(1 for i in range(n, 2*n) if bf.check(f"item_{i}"))
        print(f"Items: {n} | Bits: {bf.m} | Hashes: {bf.k}")
        print(f"False positives: {fp}/{n} = {fp/n:.4%}")
        print(f"Theoretical FP rate: {bf.fp_rate():.4%}")
