"""
3880. Minimum Absolute Difference Between Two Values
https://leetcode.com/problems/minimum-absolute-difference-between-two-values/

Pattern: Collect indices + pairwise min |i−j|
Time: O(n²)  Space: O(n)  (n ≤ 100)
Min |i−j| over nums[i]=1, nums[j]=2; else −1.

EN:
    Gather all indices of 1 and of 2. If either list is empty, return −1.
    Otherwise take the minimum absolute index gap across the two lists.

UZ:
1 va 2 indekslarini yig'amiz. Birortasi bo'sh bo'lsa −1. Aks holda ikki
ro'yxat oralig'idagi eng kichik |i−j| ni qaytaramiz.
"""

from typing import List


class Solution:
    def minAbsoluteDifference(self, nums: List[int]) -> int:
        ones: list[int] = []
        twos: list[int] = []
        for i, v in enumerate(nums):
            if v == 1:
                ones.append(i)
            elif v == 2:
                twos.append(i)

        if not ones or not twos:
            return -1

        ans = 10**9
        for i in ones:
            for j in twos:
                d = i - j if i > j else j - i
                if d < ans:
                    ans = d
        return ans
