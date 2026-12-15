"""
322. Coin Change
https://leetcode.com/problems/coin-change/

Pattern: 1D DP — unbounded knapsack / min coins.
Time: O(amount * |coins|)  Space: O(amount)
"""

from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        INF = amount + 1
        dp = [0] + [INF] * amount
        for a in range(1, amount + 1):
            best = INF
            for c in coins:
                if c <= a:
                    best = min(best, dp[a - c] + 1)
            dp[a] = best
        return dp[amount] if dp[amount] <= amount else -1
