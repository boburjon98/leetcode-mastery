"""
4132. Valid Prefix Sum Rearrangement
https://leetcode.com/problems/valid-prefix-sum-rearrangement/

Pattern: Sort + one fix swap
Time: O(n log n)  Space: O(1) extra (in-place sort)

EN:
All values are positive, so prefixes strictly increase. Sort ascending.
If some prefix hits k, swap that element with a larger later one (or rotate
the block) so the running sum jumps over k. If total == k or every value is
equal when we hit k, impossible → [].

UZ:
Barcha qiymatlar musbat — prefisklar qat'iy o'sadi. O'sish tartibida sort.
Agar biror prefisk k ga tushsa, shu elementni keyingi kattaroq bilan
almashtiramiz (yoki blokni aylantiramiz) — yig'indi k dan oshib ketadi.
Jami == k yoki hammasi teng bo'lib qolsa — imkonsiz, [].
"""

from typing import List


class Solution:
    def rearrangeArray(self, nums: List[int], k: int) -> List[int]:
        nums = sorted(nums)
        n = len(nums)
        s = 0
        for i, x in enumerate(nums):
            s += x
            if s < k:
                continue
            if s > k:
                break
            if i == n - 1 or nums[0] == nums[-1]:
                return []
            if nums[i] == nums[-1]:
                nums[i], nums[0] = nums[0], nums[i]
            nums[i], nums[-1] = nums[-1], nums[i]
            break
        return nums
