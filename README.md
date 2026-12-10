# Prime Number Toolkit

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

A command-line toolkit for prime numbers — primality testing, the Sieve of Eratosthenes, prime factorisation and finding the nth prime.

## Features

- Fast trial-division primality test (6k ± 1 optimisation)
- Sieve of Eratosthenes for all primes up to N
- Prime factorisation of any integer
- Find the nth prime number
- Built-in demo when run with no arguments

## How to Run

```bash
python3 prime_number_toolkit.py 97
python3 prime_number_toolkit.py --sieve 50
python3 prime_number_toolkit.py --factors 84
python3 prime_number_toolkit.py --nth 10
python3 prime_number_toolkit.py
```

## Example Output

```
Prime Number Toolkit - demo
========================================
Is 97 prime? True
Primes up to 30: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
Prime factors of 84: [2, 2, 3, 7]
10th prime: 29
```

## Author

**Shabd Vyas**
