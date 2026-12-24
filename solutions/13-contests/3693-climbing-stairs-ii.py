"""
3693. Climbing Stairs II
https://leetcode.com/problems/climbing-stairs-ii/

Pattern: Minimum-cost DP with jumps of length at most 3
Time: O(n)  Space: O(n)
From step i you may jump to i+1, i+2, or i+3. Landing on step j
costs costs[j] + (j-i)^2. Return the minimum cost to reach n.
n ≤ 1e5.

EN:
Let dp[j] be the cheapest cost to stand on step j. Step 0 costs
nothing. To reach step j, the previous step is j-1, j-2, or j-3
when that step exists. The jump adds the landing cost of step j
and the square of the jump length. Take the cheapest of those
predecessors. The input array stores the cost of step j at index
j-1.

UZ:
dp[j] j qadamida turishning eng arzon narxi bo'lsin. 0-qadam
hech narsa turmaydi. j qadamiga yetish uchun oldingi qadam
mavjud bo'lsa j-1, j-2 yoki j-3. Sakrash j qadamining qo'nish
narxini va sakrash uzunligi kvadratini qo'shadi. Shu
oldingilardan eng arzonini olamiz. Kirish massivi j qadam
narxini j-1 indeksda saqlaydi.
"""

from typing import List


class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        inf = 10**18
        dp = [inf] * (n + 1)
        dp[0] = 0
        for j in range(1, n + 1):
            for jump in range(1, 4):
                prev = j - jump
                if prev < 0:
                    break
                dp[j] = min(dp[j], dp[prev] + costs[j - 1] + jump * jump)
        return dp[n]
