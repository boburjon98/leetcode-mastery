"""
4030. Check ASCII Palindromic
https://leetcode.com/problems/check-ascii-palindromic/

Pattern: Simulation / string
Time: O(n)  Space: O(n)
Each char expands to 8-bit ASCII; check if the bit string is a palindrome.

EN:
    Replace every character with its 8-bit ASCII binary (leading zeros
    kept). Concatenate in order and return whether that binary string
    equals its reverse. n ≤ 100 so building the string is fine.

UZ:
Har bir belgini 8 bitli ASCII ikkilik ko'rinishiga (yetakchi nollar bilan)
almashtiramiz. Tartibda ulaymiz va hosil bo'lgan ikkilik satr o'z
teskarisiga tengligini qaytaramiz. n ≤ 100, shuning uchun qurish yetarli.
"""

class Solution:
    def isPalindromic(self, s: str) -> bool:
        b = "".join(f"{ord(c):08b}" for c in s)
        return b == b[::-1]
