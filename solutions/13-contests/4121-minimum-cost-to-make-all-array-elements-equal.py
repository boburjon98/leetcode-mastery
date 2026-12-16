"""
4121. Minimum Cost to Make All Array Elements Equal
https://leetcode.com/problems/minimum-cost-to-make-all-array-elements-equal/

Pattern: Greedy / equal runs (two pointers)
Time: O(n)  Space: O(1)

EN:
Prefix/suffix ops only copy a value from an internal index outward.
Optimal: keep one maximal equal run that overlaps (0, n-1) untouched, then
cover left and right outsides once. Cost = (left_count + right_count) * value.
Scan contiguous equal runs and take the minimum valid cost.

UZ:
Prefix/suffix operatsiyalar faqat ichki indeksdagi qiymatni tashqariga nusxa
qiladi. Optimal: (0, n-1) bilan kesishadigan maksimal teng runni saqlab,
chap va o'ng tashqi qismlarni bir marta yopamiz.
Narx = (chap + o'ng) * qiymat. Teng runlarni skanerlab minimal narxni olamiz.
"""

from math import inf
from typing import List


class Solution:
    def minCost(self, nums: List[int]) -> int:
        n = len(nums)
        ans = inf
        i = 0
        while i < n:
            j = i
            while j + 1 < n and nums[j + 1] == nums[i]:
                j += 1
            # run [i, j] can be the untouched core iff it contains an operable index
            if j > 0 and i < n - 1:
                ans = min(ans, (i + n - j - 1) * nums[i])
            i = j + 1
        return int(ans)
