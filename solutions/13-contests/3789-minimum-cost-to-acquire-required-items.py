"""
3789. Minimum Cost to Acquire Required Items
https://leetcode.com/problems/minimum-cost-to-acquire-required-items/

Pattern: Try zero, the smaller need, and the larger need of both-items
Time: O(1)  Space: O(1)
Buy type-1, type-2, and both-type items so type 1 reaches need1
and type 2 reaches need2, at minimum cost. needs ≤ 1e9.

EN:
For a chosen number of both-type items, buy the remaining type-1
and type-2 items separately. The useful both-type counts are 0,
the smaller need, and the larger need. Compute the cost of those
three choices and return the smallest one.

UZ:
Tanlangan ikkala turdagi buyumlar soni uchun qolgan 1-tur va
2-tur buyumlarini alohida sotib olamiz. Foydali ikkala-tur
sonlari 0, kichikroq ehtiyoj va kattaroq ehtiyojdir. Shu uchta
tanlovning narxini hisoblab, eng kichigini qaytaramiz.
"""


class Solution:
    def minimumCost(self, cost1: int, cost2: int, costBoth: int, need1: int, need2: int) -> int:
        def cost_for(both: int) -> int:
            rem1 = need1 - both if need1 > both else 0
            rem2 = need2 - both if need2 > both else 0
            return both * costBoth + rem1 * cost1 + rem2 * cost2

        best = cost_for(0)
        lo = need1 if need1 < need2 else need2
        hi = need1 if need1 > need2 else need2
        best = min(best, cost_for(lo), cost_for(hi))
        return best
