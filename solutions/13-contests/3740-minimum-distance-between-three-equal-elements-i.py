"""
3740. Minimum Distance Between Three Equal Elements I
https://leetcode.com/problems/minimum-distance-between-three-equal-elements-i/

Pattern: Consecutive equal indices minimize the triple span
Time: O(n)  Space: O(n)
A good triple uses three indices with the same value. Its distance
is twice the gap between the leftmost and rightmost index. n ≤ 100.

EN:
Collect the indices of each value in increasing order. For three
indices i < j < k the distance simplifies to 2 * (k - i), so the
middle index does not change the result. The smallest span for one
value therefore comes from three consecutive occurrences. Scan those
windows, keep the smallest distance, and return -1 when no value
appears three times.

UZ:
Har bir qiymat indekslarini o'sish tartibida yig'amiz. i < j < k
uchun masofa 2 * (k - i) ga soddalashadi, shuning uchun o'rta indeks
natijani o'zgartirmaydi. Bitta qiymat uchun eng kichik oraliq
ketma-ket uchta uchrashdan keladi. Shu oynalarni ko'rib, eng kichik
masofani saqlaymiz va hech bir qiymat uch marta uchramasa -1
qaytaramiz.
"""


class Solution:
    def minimumDistance(self, nums: list[int]) -> int:
        from collections import defaultdict

        pos = defaultdict(list)
        for i, x in enumerate(nums):
            pos[x].append(i)
        best = None
        for idxs in pos.values():
            for t in range(len(idxs) - 2):
                dist = 2 * (idxs[t + 2] - idxs[t])
                best = dist if best is None else min(best, dist)
        return -1 if best is None else best
