"""
PrepInsta #44 · Prime Factors of a Number · Easy · P01 Foundations
https://prepinsta.com/interview-preparation/technical-interview-questions/most-asked-coding-questions-in-placements/
Task: Return the unique prime factors of an integer n in ascending order.
Idea: Trial division up to d * d <= n, stripping each prime factor completely with while n % d == 0; any leftover n > 1 is prime.
Complexity: Trial division O(√n) time, O(1) auxiliary space (vs O(n * d) brute force).
Gotchas: Return [] consistently for n < 2 (0, 1, negatives); don't forget the final if n > 1 check (catches primes like 13 and the largest prime factor like 7 in 14).
"""


def prime_factors_brute(n: int) -> list[int]:
    if n < 2:
        return []
    result: list[int] = []
    for i in range(2, n + 1):
        if n % i == 0:
            is_prime = True
            for j in range(2, i):
                if i % j == 0:
                    is_prime = False
                    break
            if is_prime:
                result.append(i)
    return result


def prime_factors(n: int) -> list[int]:
    if n < 2:
        return []

    result: list[int] = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            result.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result


if __name__ == "__main__":
    for fn in (prime_factors_brute, prime_factors):
        assert fn(12) == [2, 3]
        assert fn(60) == [2, 3, 5]
        assert fn(36) == [2, 3]
        assert fn(13) == [13]
        assert fn(2) == [2]
        assert fn(1) == []
        assert fn(0) == []
        assert fn(-10) == []
    print("ok")
