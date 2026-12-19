"""
3836. Maximum Score Using Exactly K Pairs
https://leetcode.com/problems/maximum-score-using-exactly-k-pairs/

Pattern: 3D DP (prefix i, prefix j, exactly t pairs)
Time: O(n·m·k)  Space: O(m·k) rolling
Index-increasing pairs; score = sum of products; maximize.

EN:
    dp[j][t] = best score with current nums1 prefix, first j of nums2, t pairs.
    Transitions: skip nums1[i], skip nums2[j], or pair both
    (+ nums1[i]*nums2[j]). Roll over i; return dp[m][k].

UZ:
dp[j][t] — hozirgi nums1 prefiksi, nums2 ning birinchi j si, t juftlik.
O'tishlar: nums1[i] ni o'tkazish, nums2[j] ni o'tkazish, yoki juftlash
(+ nums1[i]*nums2[j]). i bo'yicha aylantiramiz; dp[m][k] qaytaramiz.
"""

from typing import List


class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        n, m = len(nums1), len(nums2)
        NEG = -(10**30)
        dp = [[NEG] * (k + 1) for _ in range(m + 1)]
        for j in range(m + 1):
            dp[j][0] = 0

        for i in range(1, n + 1):
            ndp = [[NEG] * (k + 1) for _ in range(m + 1)]
            for j in range(m + 1):
                ndp[j][0] = 0
                for t in range(1, k + 1):
                    best = dp[j][t]
                    if j > 0:
                        if ndp[j - 1][t] > best:
                            best = ndp[j - 1][t]
                        cand = dp[j - 1][t - 1] + nums1[i - 1] * nums2[j - 1]
                        if cand > best:
                            best = cand
                    ndp[j][t] = best
            dp = ndp

        return dp[m][k]
