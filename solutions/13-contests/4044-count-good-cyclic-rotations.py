"""
4044. Count Good Cyclic Rotations
https://leetcode.com/problems/count-good-cyclic-rotations/

Pattern: Circular half-window / doubled prefix sums
Time: O(n)  Space: O(n)
Good rotation ⇔ first-half sum > second-half sum ⇔ 2·W > total.

EN:
    For each start p, W = sum of n/2 elements on the circle from p.
    Pref on nums+nums answers every window in O(1). Count starts with 2W > total.

UZ:
Har bir start p uchun W — doirada p dan n/2 element yig'indisi.
nums+nums ustida pref har oynani O(1) da beradi. 2W > total bo'lgan
startlarni sanaymiz.
"""

from typing import List


class Solution:
    def countGoodRotations(self, nums: List[int]) -> int:
        n = len(nums)
        half = n // 2
        total = sum(nums)
        pref = [0]
        for x in nums + nums:
            pref.append(pref[-1] + x)
        ans = 0
        for p in range(n):
            w = pref[p + half] - pref[p]
            if 2 * w > total:
                ans += 1
        return ans
