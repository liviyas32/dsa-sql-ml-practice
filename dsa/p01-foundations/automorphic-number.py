"""
PrepInsta #27 · Automorphic Number Check · Easy · P01 Foundations
https://prepinsta.com/interview-preparation/technical-interview-questions/most-asked-coding-questions-in-placements/
Task: Check whether the square of a non-negative integer ends with the integer itself (e.g., 25^2 = 625).
Idea: Compute n * n and check str(n * n).endswith(str(n)); or compare digits from right to left with % 10 and // 10 for O(1) space.
Complexity: String approach O(d) time & space; digit-peeling O(d) time, O(1) space (d = digits of n).
Gotchas: Guard n < 0; avoid math.pow(n, 2) because float loses precision on large integers (use n * n); 0 and 1 are automorphic.
"""


def automorphic(n: int) -> bool:
    if n < 0:
        return False
    return str(n * n).endswith(str(n))


def automorphic_math(n: int) -> bool:
    if n < 0:
        return False
    sq = n * n
    temp = n
    while temp > 0:
        if temp % 10 != sq % 10:
            return False
        temp //= 10
        sq //= 10
    return True


if __name__ == "__main__":
    for fn in (automorphic, automorphic_math):
        assert fn(0) is True
        assert fn(1) is True
        assert fn(5) is True
        assert fn(25) is True
        assert fn(76) is True
        assert fn(376) is True
        assert fn(7) is False
        assert fn(12) is False
        assert fn(-5) is False
    print("ok")
