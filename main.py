from math import gcd, isqrt
import os

B = 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37


def prime(n):
    for a in B:
        if n % a == 0:
            return n == a
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in B:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    for c in range(1, 99):
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                z = y
                for _ in range(64):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 64
            r *= 2
        if g < n:
            return g
        g = 1
        while g == 1:
            z = (z * z + c) % n
            g = gcd(x - z, n)
        if g < n:
            return g


def fac(n, d):
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:
        fac(r, d)
        fac(r, d)
        return
    if prime(n):
        d[n] = d.get(n, 0) + 1
        return
    p = rho(n)
    fac(p, d)
    fac(n // p, d)


cache = {}


def sigma(n):
    if n not in cache:
        d = {}
        fac(n, d)
        s = 1
        for p, e in d.items():
            s *= (p ** (e + 1) - 1) // (p - 1)
        cache[n] = s
    return cache[n]


name = os.listdir("/input")[0]
a = list(map(int, open("/input/" + name).read().split()))
out = "\n".join(str(sigma(x)) for x in a[1:a[0] + 1])
open("/output/" + name[:-3] + ".out", "w").write(out + "\n")
