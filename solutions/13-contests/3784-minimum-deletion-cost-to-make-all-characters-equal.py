"""
3784. Minimum Deletion Cost to Make All Characters Equal
https://leetcode.com/problems/minimum-deletion-cost-to-make-all-characters-equal/

Pattern: Keep the letter with the largest deletion-cost sum
Time: O(n)  Space: O(1)
Delete characters so the remaining non-empty string uses one
letter, and minimize the total deletion cost. n ≤ 1e5,
cost[i] ≤ 1e9.

EN:
The kept characters must all be the same letter. For each
letter, add up the deletion costs of its positions. Keeping the
letter with the largest cost sum means deleting every other
character, and that leftover cost is the minimum. If the string
already uses one letter, the kept sum equals the total cost and
the answer is 0.

UZ:
Qoladigan belgilar bitta harf bo'lishi kerak. Har bir harf
uchun uning pozitsiyalaridagi o'chirish narxlarini qo'shamiz.
Narx yig'indisi eng katta harfni qoldirish boshqa barcha
belgilarni o'chirish demakdir va shu qolgan narx minimum.
Satr allaqachon bitta harfdan iborat bo'lsa, qoldirilgan
yig'indi umumiy narxga teng va javob 0.
"""

from typing import List


class Solution:
    def minCost(self, s: str, cost: List[int]) -> int:
        total = sum(cost)
        keep = {}
        for ch, c in zip(s, cost):
            keep[ch] = keep.get(ch, 0) + c
        return total - max(keep.values())
