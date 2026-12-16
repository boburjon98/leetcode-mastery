"""
4125. Find the Mirror Exception
https://leetcode.com/problems/find-the-mirror-exception/

Pattern: Hash set + digit reverse
Time: O(n)  Space: O(n)
Values ≤ 100, so reversing digits is O(1).

EN:
Put every value into a set. For each x (in input order), reverse its digits
arithmetically (drop leading zeros automatically). If that reverse is missing
from the set, x is the Mirror Exception — at most one distinct such value.
Otherwise return -1.

UZ:
Barcha qiymatlarni setga solamiz. Har x uchun raqamlarini arifmetik teskari
qilamiz (yetakchi nollar o'zi tushadi). Teskari setda yo'q bo'lsa — x Mirror
Exception (turli qiymatdan ko'pi bilan bitta). Aks holda -1.
"""

from typing import List


class Solution:
    def findMirrorException(self, nums: List[int]) -> int:
        seen = set(nums)
        for x in nums:
            y, t = 0, x
            while t:
                y = y * 10 + t % 10
                t //= 10
            if y not in seen:
                return x
        return -1
