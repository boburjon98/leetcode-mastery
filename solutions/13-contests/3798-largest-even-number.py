"""
3798. Largest Even Number
https://leetcode.com/problems/largest-even-number/

Pattern: Last even digit (string of 1s and 2s)
Time: O(n)  Space: O(n)
Even ⇔ ends with '2'; longest such prefix is also lexicographically largest.

EN:
    Digits are only '1' and '2', so a subsequence is even iff it ends in
    '2'. The longest even result is the prefix through the last '2'. No
    '2' → empty string.

UZ:
Faqat '1' va '2' bor, shuning uchun juft son '2' bilan tugashi kerak.
Eng uzun juft natija — oxirgi '2' gacha bo'lgan prefiks. '2' yo'q → "".
"""


class Solution:
    def largestEven(self, s: str) -> str:
        i = s.rfind("2")
        if i < 0:
            return ""
        return s[: i + 1]
