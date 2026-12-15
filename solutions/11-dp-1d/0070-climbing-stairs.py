"""
70. Climbing Stairs
https://leetcode.com/problems/climbing-stairs/

Pattern: 1D DP — Fibonacci recurrence.
Time: O(n)  Space: O(1)
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        a, b = 1, 2
        for _ in range(3, n + 1):
            a, b = b, a + b
        return b
