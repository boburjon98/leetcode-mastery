"""
3904. Smallest Stable Index II
https://leetcode.com/problems/smallest-stable-index-ii/

Pattern: Prefix maximum and suffix minimum
Time: O(n)  Space: O(n)
Index i is stable when max(nums[0..i]) - min(nums[i..n-1]) ≤ k.
Return the smallest stable index, or -1. n ≤ 1e5.

EN:
Build the minimum of every suffix. Then scan left to right while
keeping the prefix maximum. The first index where that maximum
minus the suffix minimum is at most k is the answer. If no index
passes, return -1.

UZ:
Har bir suffiks minimumini quramiz. Keyin prefiks maksimumini
saqlab, chapdan o'ngga yuramiz. Shu maksimumdan suffiks
minimumini ayirganda k dan oshmaydigan birinchi indeks javob
bo'ladi. Hech bir indeks o'tmasa, -1 qaytaramiz.
"""

from typing import List


class Solution:
    def firstStableIndex(self, nums: List[int], k: int) -> int:
        n = len(nums)
        suf = [0] * n
        suf[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suf[i] = min(suf[i + 1], nums[i])
        pref = 0
        for i, x in enumerate(nums):
            if x > pref:
                pref = x
            if pref - suf[i] <= k:
                return i
        return -1
