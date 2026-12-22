"""
3755. Find Maximum Balanced XOR Subarray Length
https://leetcode.com/problems/find-maximum-balanced-xor-subarray-length/

Pattern: Prefix XOR and even-odd balance with a first-seen map
Time: O(n)  Space: O(n)
Longest subarray whose XOR is 0 and that has equally many even
and odd values. Return 0 if none exists. n ≤ 1e5.

EN:
Walk the array while keeping the prefix XOR and a balance that
rises by 1 for an even value and falls by 1 for an odd value.
A subarray has XOR 0 and equal even and odd counts exactly when
these two prefix values match an earlier prefix, including the
empty prefix before the array. Store the first index of each
pair and, on a repeat, update the best length with the distance
from that first index.

UZ:
Massiv bo'ylab prefiks XOR ni va juft qiymat uchun 1 ga
oshadigan, toq qiymat uchun 1 ga kamayadigan balansni
yuritamiz. Qism massivning XOR i 0 va juft hamda toq sonlari
teng bo'lishi, shu ikki prefiks qiymati oldingi prefiks bilan,
shu jumladan massivdan oldingi bo'sh prefiks bilan, mos
kelganda sodir bo'ladi. Har bir juftlikning birinchi indeksini
saqlaymiz va takrorlanganda eng yaxshi uzunlikni shu birinchi
indeksdan masofa bilan yangilaymiz.
"""

from typing import List


class Solution:
    def maxBalancedSubarray(self, nums: List[int]) -> int:
        first = {(0, 0): -1}
        xr = 0
        bal = 0
        best = 0
        for i, x in enumerate(nums):
            xr ^= x
            bal += 1 if x % 2 == 0 else -1
            key = (xr, bal)
            if key in first:
                best = max(best, i - first[key])
            else:
                first[key] = i
        return best
