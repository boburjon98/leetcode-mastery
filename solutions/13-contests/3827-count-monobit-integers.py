"""
3827. Count Monobit Integers
https://leetcode.com/problems/count-monobit-integers/

Pattern: Bitmask enumeration
Time: O(log n)  Space: O(1)
Monobit = all bits equal ⇒ 0 or 1, 3, 7, 15, … (2^t − 1).

EN:
    Count 0, then generate Mersenne numbers via x = (x << 1) | 1 while
    x ≤ n. Equivalent closed form: (n + 1).bit_length().

UZ:
0 ni sanaymiz, keyin x = (x << 1) | 1 bilan Mersenne sonlarini x ≤ n
gacha yaratamiz. Yopiq formula: (n + 1).bit_length().
"""


class Solution:
    def countMonobit(self, n: int) -> int:
        ans = 1  # include 0
        x = 1
        while x <= n:
            ans += 1
            x = (x << 1) | 1
        return ans
