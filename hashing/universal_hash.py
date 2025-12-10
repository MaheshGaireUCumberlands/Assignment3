import random

class UniversalHash:
    def __init__(self, m):
        # choose random a, b for hash function: h(k) = (a * k + b) mod p mod m
        # Use a large prime p
        self.m = m
        self.p = 2**61 - 1  # Mersenne-ish prime for convenience
        self.a = random.randrange(1, self.p-1)
        self.b = random.randrange(0, self.p-1)

    def _to_int(self, key):
        if isinstance(key, int):
            return key
        # for strings, convert to integer via rolling polynomial
        if isinstance(key, str):
            h = 0
            for ch in key:
                h = (h * 257 + ord(ch)) % self.p
            return h
        # fallback: use built-in hash
        return abs(hash(key)) % self.p

    def hash(self, key):
        k = self._to_int(key)
        return (self.a * k + self.b) % self.p
