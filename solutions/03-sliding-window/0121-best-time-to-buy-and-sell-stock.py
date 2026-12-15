"""
121. Best Time to Buy and Sell Stock
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Pattern: Sliding / running minimum (one pass).
Time: O(n)  Space: O(1)
"""

from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        low = prices[0]
        for p in prices[1:]:
            if p < low:
                low = p
            else:
                best = max(best, p - low)
        return best
