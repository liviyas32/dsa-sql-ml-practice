"""
PrepInsta #45 · Convert Digits to Words · Easy · P01 Foundations
https://prepinsta.com/interview-preparation/technical-interview-questions/most-asked-coding-questions-in-placements/
Task: Convert an integer into its English words representation.
Idea: Delegate conversion to the third-party num2words library (pip install num2words).
Complexity: O(log10 n) time, O(log10 n) space.
Gotchas: Requires third-party package num2words (not in the standard library); default English output uses hyphens and "and" (e.g., 42 -> "forty-two", 105 -> "one hundred and five").
"""

from num2words import num2words


def digit_words(num: int) -> str:
    return num2words(num)


if __name__ == "__main__":
    assert digit_words(0) == "zero"
    assert digit_words(42) == "forty-two"
    assert digit_words(105) == "one hundred and five"
    assert digit_words(-42) == "minus forty-two"
    print("ok")
