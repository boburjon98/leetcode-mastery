"""
3826. Minimum Partition Score
https://leetcode.com/problems/minimum-partition-score/

Pattern: Partition DP + Knuth / DnC opt
Time: O(k · n²) worst / faster with opt  Space: O(n)
Split into k pieces; minimize Σ sum·(sum+1)/2 over pieces.

EN:
    Prefix sums give piece cost f(pref[i]−pref[j]). DP layers by piece count;
    convex cost ⇒ optimal split points are monotone, so divide-and-conquer
    optimizes each layer over candidate j ranges.

UZ:
Prefiks yig'indilar bo'lak narxini f(pref[i]−pref[j]) beradi. Bo'lak soni
bo'yicha DP; konveks narx ⇒ optimal split monoton, shuning uchun har qatlam
divide-and-conquer bilan tezlanadi.
"""

from typing import List


class Solution:
    def minPartitionScore(self, nums: List[int], k: int) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x

        def f(s: int) -> int:
            return s * (s + 1) // 2

        INF = 10**30
        dp = [INF] * (n + 1)
        dp[0] = 0
        for t in range(1, k + 1):
            ndp = [INF] * (n + 1)
            if t == 1:
                for i in range(1, n + 1):
                    ndp[i] = f(pref[i])
            else:

                def compute(l: int, r: int, optl: int, optr: int) -> None:
                    if l > r:
                        return
                    mid = (l + r) // 2
                    best = INF
                    bestk = optl
                    hi = min(mid - 1, optr)
                    for j in range(optl, hi + 1):
                        if dp[j] >= INF:
                            continue
                        val = dp[j] + f(pref[mid] - pref[j])
                        if val < best:
                            best = val
                            bestk = j
                    ndp[mid] = best
                    compute(l, mid - 1, optl, bestk)
                    compute(mid + 1, r, bestk, optr)

                compute(t, n, t - 1, n - 1)
            dp = ndp
        return dp[n]
