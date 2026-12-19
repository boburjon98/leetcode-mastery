"""
3861. Minimum Capacity Box
https://leetcode.com/problems/minimum-capacity-box/

Pattern: Linear scan for the smallest feasible capacity
Time: O(n)  Space: O(1)
Return the index of the smallest box that can hold the item. On a tie,
keep the smallest index. n ≤ 100.

EN:
Walk the capacities from left to right. Ignore every box smaller than
the item. Among the boxes that fit, keep the one with the smallest
capacity. A later box replaces the current choice only when its
capacity is strictly smaller, so the earliest index wins a tie. If no
box fits, the stored index stays -1.

UZ:
Sig'imlarni chapdan o'ngga ko'rib chiqamiz. Buyumdan kichik har qutini
o'tkazib yuboramiz. Sig'adigan qutilar orasidan eng kichik sig'imlisini
saqlaymiz. Keyingi quti joriy tanlovni faqat sig'imi qat'iy kichik
bo'lganda almashtiradi, shuning uchun tenglikda eng erta indeks yutadi.
Hech quti sig'masa, saqlangan indeks -1 bo'lib qoladi.
"""


class Solution:
    def minimumIndex(self, capacity: list[int], itemSize: int) -> int:
        best_i = -1
        best_c = None
        for i, c in enumerate(capacity):
            if c >= itemSize and (best_c is None or c < best_c):
                best_c = c
                best_i = i
        return best_i
