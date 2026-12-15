"""Fastest Python factorer: primorial-gcd trial division, deterministic
Miller-Rabin for <2^64, perfect-power checks, Pollard-Brent rho."""
import os
from math import gcd, isqrt


def _small_primes():
    bs = bytearray(b"\x01") * 1000
    bs[0] = bs[1] = 0
    for i in range(2, 32):
        if bs[i]:
            bs[i * i:1000:i] = b"\x00" * len(range(i * i, 1000, i))
    return [i for i in range(1000) if bs[i]]


PRIMES = _small_primes()
PRIMORIAL = 1
for _p in PRIMES:
    PRIMORIAL *= _p


def is_prime(m):
    """Deterministic for m < 2^62; m odd, no prime factor below 1000."""
    if m < 1000000:
        return True
    d = m - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if m < 3215031751:
        bases = (2, 3, 5, 7)
    elif m < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        x = pow(a, d, m)
        if x == 1 or x == m - 1:
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Pollard-Brent: return a nontrivial factor of composite n."""
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                m = 128 if r - k >= 128 else r - k
                for _ in range(m // 8):
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                for _ in range(m % 8):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys if x > ys else ys - x, n)
        if g != n:
            return g
        c += 1


def factor(n):
    out = []
    m = n
    g = gcd(m, PRIMORIAL)
    if g > 1:
        for p in PRIMES:
            if p * p > g:
                break
            if g % p == 0:
                g //= p
                while m % p == 0:
                    m //= p
                    out.append(p)
        if g > 1:
            # g is prime (all smaller primes already ruled out)
            while m % g == 0:
                m //= g
                out.append(g)
    # Remaining m and every part split from it have no factor below 1000,
    # so the stack loop needs no further trial division.
    stack = [m] if m > 1 else []
    while stack:
        m = stack.pop()
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        c = round(m ** (1 / 3))
        for cand in (c - 1, c, c + 1):
            if cand > 1 and cand * cand * cand == m:
                stack.extend((cand, cand, cand))
                break
        else:
            if is_prime(m):
                out.append(m)
            else:
                d = rho(m)
                stack.append(d)
                stack.append(m // d)
    out.sort()
    return out


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))
    cache = {}
    lines = []
    for x in nums[1:1 + nums[0]]:
        line = cache.get(x)
        if line is None:
            line = " ".join(map(str, factor(x)))
            cache[x] = line
        lines.append(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
