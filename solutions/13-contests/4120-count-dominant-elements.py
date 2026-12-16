"""
4120. Count Dominant Elements
https://leetcode.com/problems/count-dominant-elements/

Pattern: One-pass neighbor check
Time: O(n)  Space: O(1)

EN:
    nums[i] is dominant if it is ≥ the average of its existing neighbors
    (sole element always counts). Equivalent integer form: sum of
    (nums[i] − neighbor) over existing neighbors is ≥ 0 — same as
    2·nums[i] ≥ left+right in the middle, and endpoint ≥ its one neighbor.

UZ:
nums[i] dominant, agar mavjud qo'shnilarining o'rtachasidan ≥ bo'lsa
(yagona element doim). Teng butun shakl: mavjud qo'shnilar bo'yicha
(nums[i] − neighbor) yig'indisi ≥ 0 — o'rtada 2·nums[i] ≥ left+right,
uchlarda esa bitta qo'shnidan ≥.
"""

from typing import List


class Solution:
    def countDominantElements(self, nums: List[int]) -> int:
        return sum(
            (nums[i] - nums[i - 1] if i - 1 >= 0 else 0)
            + (nums[i] - nums[i + 1] if i + 1 < len(nums) else 0)
            >= 0
            for i in range(len(nums))
        )
