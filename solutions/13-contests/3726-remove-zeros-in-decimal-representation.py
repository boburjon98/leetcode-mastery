"""
3726. Remove Zeros in Decimal Representation
https://leetcode.com/problems/remove-zeros-in-decimal-representation/

Pattern: Drop zero digits from the decimal string
Time: O(log n)  Space: O(log n)
Remove every zero digit from n and return the remaining integer.
1 ≤ n ≤ 1e15.

EN:
Write n in decimal and keep only the characters that are not '0'.
The kept digits, read left to right, form the required integer.
A positive n always keeps at least one digit.

UZ:
n ni o'nlik ko'rinishda yozamiz va faqat '0' bo'lmagan belgilarni
saqlaymiz. Saqlangan raqamlar chapdan o'ngga kerakli butun sonni
hosil qiladi. Musbat n har doim kamida bitta raqamni qoldiradi.
"""


class Solution:
    def removeZeros(self, n: int) -> int:
        return int("".join(ch for ch in str(n) if ch != "0"))
