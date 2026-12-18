"""
3754. Concatenate Non-Zero Digits and Multiply by Sum I
https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/

Pattern: Digit filter and concatenation
Time: O(d)  Space: O(d)
Drop zero digits, concatenate the rest in order, and multiply by their
digit sum. n ≤ 1e9, so there are at most 10 digits.

EN:
Read the decimal digits of n and keep only the non-zero ones, in the
same order. If none remain, the formed number is 0 and the answer is 0.
Otherwise join those digits into x and multiply x by the sum of the
same digits.

UZ:
n ning o'nlik raqamlarini o'qiymiz va faqat noldan farqli larini shu
tartibda saqlaymiz. Hech biri qolmasa, hosil bo'lgan son 0 va javob 0.
Aks holda shu raqamlarni x ga birlashtirib, x ni o'sha raqamlar
yig'indisiga ko'paytiramiz.
"""


class Solution:
    def sumAndMultiply(self, n: int) -> int:
        digits = [ch for ch in str(n) if ch != "0"]
        if not digits:
            return 0
        x = int("".join(digits))
        return x * sum(int(ch) for ch in digits)
