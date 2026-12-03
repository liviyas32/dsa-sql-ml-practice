"""
PrepInsta #6 · Palindrome String Check · Easy · P01 Foundations
https://prepinsta.com/interview-preparation/technical-interview-questions/most-asked-coding-questions-in-placements/
Task: Check whether a string reads the same forward and backward.
Idea: Compare the string directly with its reversed slice s[::-1].
Complexity: O(n) time, O(n) space (slice allocates a reversed copy; two pointers cuts space to O(1)).
Gotchas: Case-sensitive ("Madam" -> False unless normalized with .lower()); empty and single-character strings are palindromes.
"""


def palindrome_check(s: str) -> bool:
    return s == s[::-1]


if __name__ == "__main__":
    assert palindrome_check("madam") is True
    assert palindrome_check("racecar") is True
    assert palindrome_check("hello") is False
    assert palindrome_check("") is True
    assert palindrome_check("a") is True
    assert palindrome_check("Madam") is False
    print("ok")
