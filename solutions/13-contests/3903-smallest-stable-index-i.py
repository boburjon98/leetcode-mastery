"""
3903. Smallest Stable Index I
https://leetcode.com/problems/smallest-stable-index-i/

Pattern: Prefix maximum and suffix minimum
Time: O(n)  Space: O(n)
Return the smallest index whose prefix maximum minus suffix
minimum is at most k, or -1. n ≤ 100.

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


class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        suffix_min = [0] * n
        suffix_min[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suffix_min[i] = min(suffix_min[i + 1], nums[i])
        pref = 0
        for i, x in enumerate(nums):
            if x > pref:
                pref = x
            if pref - suffix_min[i] <= k:
                return i
        return -1
