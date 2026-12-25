"""
3783. Mirror Distance of an Integer
https://leetcode.com/problems/mirror-distance-of-an-integer/

Pattern: Reverse the digits and take the absolute difference
Time: O(log n)  Space: O(log n)
The mirror distance is abs(n - reverse(n)), where reverse(n)
is the integer formed by reversing the digits of n. n ≤ 1e9.

EN:
The reversed digits are the decimal string of n written
backwards. Converting that string back to an integer drops
any leading zeros that the reversal produced, which matches
the problem's reverse. The mirror distance is then the
absolute difference between n and that reversed integer.

UZ:
Teskari raqamlar n ning o'nlik yozuvini orqaga o'qishdir.
Shu satrni yana butun songa aylantirish teskari qilishda
hosil bo'lgan bosh nollarni tashlab yuboradi, bu masaladagi
reverse ga mos keladi. Ko'zgu masofasi keyin n va shu
teskari butun son orasidagi absolut farqdir.
"""


class Solution:
    def mirrorDistance(self, n: int) -> int:
        return abs(n - int(str(n)[::-1]))
