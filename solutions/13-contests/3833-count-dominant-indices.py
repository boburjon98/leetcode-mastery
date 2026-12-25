"""
3833. Count Dominant Indices
https://leetcode.com/problems/count-dominant-indices/

Pattern: Suffix sum + cross-multiply compare
Time: O(n)  Space: O(n)  (O(1) with reverse scan)
Dominant if nums[i] > average of elements strictly to its right.

EN:
    Precompute suffix sums. For i < n-1, nums[i] is dominant iff
    nums[i] * (n-1-i) > suf[i+1] (avoids floats). Rightmost index never counts.

UZ:
Sufiks yig'indilarini hisoblaymiz. i < n-1 uchun nums[i] dominant, agar
nums[i]*(n-1-i) > suf[i+1] (float yo'q). Eng o'ng indeks hech qachon hisoblanmaydi.
"""

from typing import List


class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return 0

        suf = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf[i] = suf[i + 1] + nums[i]

        ans = 0
        for i in range(n - 1):
            cnt = n - 1 - i
            if nums[i] * cnt > suf[i + 1]:
                ans += 1
        return ans
