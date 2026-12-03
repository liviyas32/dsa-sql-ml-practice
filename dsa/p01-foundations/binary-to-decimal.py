"""
PrepInsta #25 · Binary to Decimal Conversion · Easy · P01 Foundations
https://prepinsta.com/interview-preparation/technical-interview-questions/most-asked-coding-questions-in-placements/
Task: Convert a non-negative binary integer to its base-10 value without using int(s, 2).
Idea: Peel digits right-to-left with % 10 and // 10, adding remainder * power while doubling power each step.
Complexity: O(d) time, O(1) space (d = number of binary digits).
Gotchas: Validate that every digit is 0 or 1 and reject negatives (ValueError); integer input drops leading zeros; built-in shortcut is int("1010", 2).
"""


def binary_decimal(num: int) -> int:
    if num < 0:
        raise ValueError("Input must be a non-negative binary integer")

    power = 1
    result = 0

    while num > 0:
        remainder = num % 10
        if remainder not in (0, 1):
            raise ValueError(f"Invalid binary digit: {remainder}")
        result += remainder * power
        num //= 10
        power *= 2

    return result


if __name__ == "__main__":
    assert binary_decimal(0) == 0
    assert binary_decimal(1) == 1
    assert binary_decimal(1010) == 10
    assert binary_decimal(11111111) == 255
    for bad in (-101, 102):
        try:
            binary_decimal(bad)
            assert False, f"Expected ValueError for {bad}"
        except ValueError:
            pass
    print("ok")
