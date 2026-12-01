#!/usr/bin/env python3
"""Cross-check the eventual congruence criterion for the PII first obstruction."""
from fractions import Fraction
from math import gcd, isqrt


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def is_prime(p):
    return p > 1 and all(p % q for q in range(2, isqrt(p) + 1))


def direct_zero(a, b, p):
    require(p > 3 and gcd(p, b) == 1, "direct_zero requires p>3 and p coprime to b")
    r = p // 6
    # The allowed j are -r,...,r; modulo p these are 0,...,r and p-r,...,p-1.
    j = (a * pow((3 * b) % p, -1, p)) % p
    return j <= r or j >= p - r


def residue_classes(a, b):
    if b < 3:
        raise ValueError("use the special cases for b=1,2")
    modulus = 3 * b
    return {
        u for u in range(modulus)
        if gcd(u, modulus) == 1
        and any((ell * u + a) % modulus == 0
                for ell in range(-b, b + 1) if 0 < 2 * abs(ell) < b)
    }


def eventual_zero(a, b, p, classes=None):
    if b == 1:
        return a % 3 == 0
    if b == 2:
        return (p - abs(a)) % 6 == 0
    if classes is None:
        classes = residue_classes(a, b)
    return p % (3 * b) in classes


def root_class_count_formula(a, b):
    if b < 3:
        raise ValueError("not a b>=3 formula")
    if a % 3:
        return 2 * sum(gcd(ell, 3 * b) == 1
                       for ell in range(1, b) if 2 * ell < b)
    return 4 * sum(gcd(m, b) == 1
                   for m in range(1, b) if 6 * m < b)


def main():
    primes = [p for p in range(5, 601) if is_prime(p)]
    count = 0
    examples = 0
    for b in range(1, 31):
        for a in range(-35, 36):
            if gcd(a, b) != 1:
                continue
            classes = None
            if b >= 3:
                classes = residue_classes(a, b)
                actual_count = len(classes)
                expected_count = root_class_count_formula(a, b)
                require(actual_count == expected_count,
                        f"a={a}, b={b}: class count {actual_count}, expected {expected_count}")
                examples += 1
            bound = max(3, 2 * abs(a) + (5 * b if b >= 3 else 0))
            for p in primes:
                if p <= bound or gcd(p, b) != 1:
                    continue
                actual = direct_zero(a, b, p)
                expected = eventual_zero(a, b, p, classes)
                require(actual == expected,
                        f"a={a}, b={b}, p={p}: direct={actual}, formula={expected}")
                count += 1
    print(f"eventual periodicity: {count} prime/parameter checks")
    print(f"exact residue counts: {examples} coprime parameters b>=3")

    samples = [
        (1, 2, Fraction(1, 2)),
        (3, 2, Fraction(1)),
        (1, 3, Fraction(2, 3)),
        (1, 4, Fraction(1, 2)),
        (3, 7, Fraction(2, 3)),
        (3, 5, Fraction(1)),
    ]
    for a, b, expected_bad in samples:
        if b == 2:
            density_bad = Fraction(1) if a % 3 == 0 else Fraction(1, 2)
        else:
            modulus = 3 * b
            phi = sum(gcd(u, modulus) == 1 for u in range(modulus))
            density_bad = Fraction(phi - len(residue_classes(a, b)), phi)
        require(density_bad == expected_bad,
                f"a={a}, b={b}: density {density_bad}, expected {expected_bad}")
    print("sample prime densities: six cases verified exactly")


if __name__ == "__main__":
    main()
