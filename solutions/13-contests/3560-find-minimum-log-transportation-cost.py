"""
3560. Find Minimum Log Transportation Cost
https://leetcode.com/problems/find-minimum-log-transportation-cost/

Pattern: Cut each oversized log once at length k
Time: O(1)  Space: O(1)
Two logs of lengths n and m must fit on trucks that each carry
one piece of length at most k. Cutting x into len1 and len2
costs len1 * len2. Return the minimum total cut cost. The
input is always transportable. 2 ≤ k ≤ 1e5, 1 ≤ n, m ≤ 2k.

EN:
A log that is already at most k needs no cut. A longer log is
at most 2k, so one cut is enough: keep a piece of length k
and a remainder of n - k, or m - k. That split costs
(n - k) * k or (m - k) * k. Add the cost of every oversized
log. If both logs already fit, the cost is 0.

UZ:
Allaqachon k dan oshmagan yog'och kesilmaydi. Uzunroq yog'och
ko'pi bilan 2k, shuning uchun bitta kesish yetadi: k uzunlikdagi
bo'lak va n - k yoki m - k qoldiq. Bu bo'linish (n - k) * k
yoki (m - k) * k turadi. Har bir oshiqcha yog'och narxini
qo'shamiz. Ikkala yog'och ham sig'sa, narx 0.
"""


class Solution:
    def minCuttingCost(self, n: int, m: int, k: int) -> int:
        cost = 0
        if n > k:
            cost += (n - k) * k
        if m > k:
            cost += (m - k) * k
        return cost
