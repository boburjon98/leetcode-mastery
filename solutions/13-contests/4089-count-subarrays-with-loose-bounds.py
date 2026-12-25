"""
4089. Count Subarrays With Loose Bounds
https://leetcode.com/problems/count-subarrays-with-loose-bounds/

Pattern: Run lengths of in-range values
Time: O(n)  Space: O(1)
Count subarrays whose every element lies in [minK, maxK].

EN:
    Split nums into maximal runs of values inside [minK, maxK]. A run of
    length L contributes L·(L+1)/2 subarrays. Walk left to right: while the
    current value stays in range, extend the run and add its length.

UZ:
nums ni [minK, maxK] ichidagi maksimal bo'laklarga ajratamiz. L uzunlikdagi
bo'lak L·(L+1)/2 ta subarray beradi. Chapdan o'ngga: qiymat oralig'da
bo'lsa run ni uzaytirib uzunligini qo'shamiz.
"""

from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], minK: int, maxK: int) -> int:
        ans = 0
        run = 0
        for x in nums:
            if minK <= x <= maxK:
                run += 1
                ans += run
            else:
                run = 0
        return ans
