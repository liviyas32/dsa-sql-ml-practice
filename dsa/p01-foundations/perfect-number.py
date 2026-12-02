"""
PrepInsta #4 · Perfect Number Check · Easy · P01 Foundations
https://prepinsta.com/interview-preparation/technical-interview-questions/most-asked-coding-questions-in-placements/
Task: Check whether a positive integer equals the sum of its proper divisors (excluding itself).
Idea: Brute force sums divisors in 1..num-1; optimal loops 2..isqrt(num) adding divisor pairs (i, num // i).
Complexity: Brute force O(n) time, O(n) space; optimal O(√n) time, O(1) space.
Gotchas: Must guard num <= 1 (otherwise num = 0 returns True); avoid double-counting i when i * i == num.
"""

import math


def perfect_number_brute(num: int) -> bool:
    if num <= 1:
        return False
    factors = [i for i in range(1, num) if num % i == 0]
    return sum(factors) == num


def perfect_number(num: int) -> bool:
    if num <= 1:
        return False
    total = 1
    for i in range(2, math.isqrt(num) + 1):
        if num % i == 0:
            total += i
            other = num // i
            if other != i:
                total += other
    return total == num


if __name__ == "__main__":
    for fn in (perfect_number_brute, perfect_number):
        assert fn(6) is True
        assert fn(28) is True
        assert fn(496) is True
        assert fn(36) is False
        assert fn(1) is False
        assert fn(0) is False
        assert fn(-6) is False
    print("ok")
