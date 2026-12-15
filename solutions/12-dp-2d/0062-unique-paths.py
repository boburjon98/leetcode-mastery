"""
62. Unique Paths
https://leetcode.com/problems/unique-paths/

Pattern: 2D DP — grid paths from top-left to bottom-right.
Time: O(m * n)  Space: O(n) rolling
"""


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for _ in range(1, m):
            for c in range(1, n):
                dp[c] += dp[c - 1]
        return dp[-1]
