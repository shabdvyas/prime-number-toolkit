#!/usr/bin/env python3
"""Prime Number Toolkit - primality test, sieve, factorisation, nth prime.
Usage: python3 prime_number_toolkit.py 97
       python3 prime_number_toolkit.py --sieve 50
       python3 prime_number_toolkit.py --factors 84
       python3 prime_number_toolkit.py --nth 10
       python3 prime_number_toolkit.py        (runs a built-in demo)
"""
import math
import sys


def is_prime(n):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def sieve(limit):
    if limit < 2:
        return []
    is_composite = [False] * (limit + 1)
    for i in range(2, int(math.isqrt(limit)) + 1):
        if not is_composite[i]:
            for j in range(i * i, limit + 1, i):
                is_composite[j] = True
    return [i for i in range(2, limit + 1) if not is_composite[i]]


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append(n)
    return factors


def nth_prime(n):
    if n < 1:
        raise ValueError("n must be at least 1.")
    count, candidate = 0, 1
    while count < n:
        candidate += 1
        if is_prime(candidate):
            count += 1
    return candidate


def main():
    args = sys.argv[1:]
    if not args:
        print("Prime Number Toolkit - demo")
        print("=" * 40)
        print(f"Is 97 prime? {is_prime(97)}")
        print(f"Is 100 prime? {is_prime(100)}")
        print(f"Primes up to 30: {sieve(30)}")
        print(f"Prime factors of 84: {prime_factors(84)}")
        print(f"10th prime: {nth_prime(10)}")
        return
    if args[0] == "--sieve":
        print(f"Primes up to {args[1]}: {sieve(int(args[1]))}")
    elif args[0] == "--factors":
        n = int(args[1])
        print(f"Prime factors of {n}: {prime_factors(n)}")
    elif args[0] == "--nth":
        n = int(args[1])
        print(f"The {n}th prime is {nth_prime(n)}")
    else:
        for token in args:
            n = int(token)
            print(f"{n} is {'prime' if is_prime(n) else 'not prime'}"
                  f" | factors: {prime_factors(n) if n > 1 else []}")


if __name__ == "__main__":
    main()
