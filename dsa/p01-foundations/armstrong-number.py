"""
PrepInsta #20 · Armstrong Number Check · Easy · P01 Foundations
https://prepinsta.com/interview-preparation/technical-interview-questions/most-asked-coding-questions-in-placements/
Task: Check whether a non-negative integer equals the sum of its digits each raised to the power of the digit count.
Idea: Find digit count d = len(str(n)), peel digits with % 10 and // 10, sum remainder ** d, and compare with n.
Complexity: O(d) time, O(d) space (d = number of digits; O(1) space if counting digits in a loop).
Gotchas: Guard n < 0 (returns False); 0 and all single-digit numbers 1-9 are Armstrong numbers (e.g., 9**1 == 9); don't hardcode power = 3 (9474 is 4-digit).
"""


def armstrong_number(n: int) -> bool:
    if n < 0:
        return False

    power = len(str(n))
    temp = n
    add = 0

    while temp > 0:
        remainder = temp % 10
        add += remainder ** power
        temp = temp // 10

    return add == n


if __name__ == "__main__":
    assert armstrong_number(153) is True
    assert armstrong_number(9474) is True
    assert armstrong_number(9) is True
    assert armstrong_number(0) is True
    assert armstrong_number(123) is False
    assert armstrong_number(-153) is False
    print("ok")
