"""
4053. Minimum Operations to Make Every Element Palindromic
https://leetcode.com/problems/minimum-operations-to-make-every-element-palindromic/

Pattern: Precompute palindromes + binary search (parity invariant)
Time: O(M log M + n log M)  Space: O(M)
M ≈ 2e5 palindromes from prefixes 1..1e5

EN:
Each op ±2 keeps parity, so x can only reach a same-parity positive
palindrome. Elements are independent: cost for x is |x-p|/2 to the nearest
such p. Build all even/odd-length palindromes by mirroring prefixes
1..1e5 into two sorted lists by parity; bisect each x and take the closer
neighbor.

UZ:
Har ±2 operatsiya juftlikni saqlaydi — x faqat shu juftlikdagi musbat
palindromga yetadi. Elementlar mustaqil: x uchun eng yaqin p ga |x-p|/2.
1..1e5 prefikslarini oynalab juft/toq uzunlikdagi barcha palindromlarni
ikki tartiblangan ro'yxatga solamiz; har x uchun bisect + eng yaqin qo'shni.
"""

from bisect import bisect_left
from math import inf
from typing import List

_PS: list[list[int]] = [[], []]
for _i in range(1, 10**5 + 1):
    _s = str(_i)
    _x = int(_s + _s[::-1])
    _PS[_x & 1].append(_x)
    _y = int(_s + _s[:-1][::-1])
    _PS[_y & 1].append(_y)
for _p in _PS:
    _p.sort()


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        ans = 0
        for x in nums:
            p = _PS[x & 1]
            i = bisect_left(p, x)
            t = inf
            if i < len(p):
                t = p[i] - x
            if i:
                t = min(t, x - p[i - 1])
            ans += t // 2
        return ans
