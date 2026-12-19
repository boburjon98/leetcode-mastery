"""
4133. Longest Mirror Subsequence
https://leetcode.com/problems/longest-mirror-subsequence/

Pattern: Interval DP on half-sum difference
Time: O(n^3 * v)  Space: O(n^2 * v)  (v = max-min)

EN:
A mirror needs first-half sum == second-half sum (odd length: ignore middle).
DP on subarray length: longest subsequence with half-sum difference d.
Transitions: drop left, drop right, or take both ends (+2 length, adjust d).
Answer is length with difference 0 on the full array.

UZ:
Mirror: birinchi yarim yig'indisi == ikkinchi yarim (toq uzunlikda o'rta
element e'tiborga olinmaydi). Interval DP: yarim-yig'indi farqi d bo'lgan
eng uzun subsequence. O'tishlar: chapni tashlash, o'ngni tashlash, yoki
ikkala uchni olish (+2, d ni tuzatish). Javob — butun massivda farq 0.
"""

from math import inf
from typing import List


class Solution:
    def longestMirrorSubsequence(self, nums: List[int]) -> int:
        n = len(nums)
        mn, mx = min(nums), max(nums)
        v = mx - mn
        m = n // 2 * v
        w = m * 2 + 1

        prev = [[-inf] * w for _ in range(n)]
        for i in range(n):
            prev[i][m] = 1

        prev2 = None
        for length in range(2, n + 1):
            sz = n - length + 1
            cur = [[-inf] * w for _ in range(sz)]
            bound = length // 2 * v
            lo, hi = m - bound, m + bound
            for i in range(sz):
                j = i + length - 1
                delta = nums[i] - nums[j]
                cur[i][delta + m] = 2
                for k in range(lo, hi + 1):
                    cur[i][k] = max(cur[i][k], prev[i][k], prev[i + 1][k])
                    kk = k - delta
                    if length >= 3 and 0 <= kk < w:
                        cur[i][k] = max(cur[i][k], prev2[i + 1][kk] + 2)
            prev2, prev = prev, cur
        return int(prev[0][m])
