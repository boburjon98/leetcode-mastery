"""
4141. Longest Subsequence With Prime Differences II
https://leetcode.com/problems/longest-subsequence-with-prime-differences-ii/

Pattern: 1D DP + sieve
Time: O(V log log V + n^2)  Space: O(V + n)
V = max abs difference; n <= 1000

EN:
Like LIS, but transition when abs(nums[i]-nums[j]) is prime.
dp[i] = 1 + max dp[j] over valid j. Sieve primes up to the needed range.

UZ:
LIS ga o'xshash, lekin o'tish abs(nums[i]-nums[j]) tub bo'lganda.
dp[i] = 1 + max dp[j]. Kerakli diapazongacha tub sonlarni elaklaymiz.
"""

from typing import List


class Solution:
    def longestGoodSubsequence(self, nums: List[int]) -> int:
        mx = max(nums)
        mn = min(nums)
        limit = mx - mn
        is_comp = bytearray(limit + 1)
        if limit >= 0:
            is_comp[0] = 1
        if limit >= 1:
            is_comp[1] = 1
        r = int(limit**0.5) + 1
        for i in range(2, r):
            if not is_comp[i]:
                for j in range(i * i, limit + 1, i):
                    is_comp[j] = 1

        n = len(nums)
        dp = [1] * n
        ans = 1
        for i in range(n):
            xi = nums[i]
            best = 1
            for j in range(i):
                if not is_comp[abs(xi - nums[j])]:
                    best = max(best, dp[j] + 1)
            dp[i] = best
            ans = max(ans, best)
        return ans
