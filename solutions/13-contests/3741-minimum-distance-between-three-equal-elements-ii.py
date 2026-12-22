"""
3741. Minimum Distance Between Three Equal Elements II
https://leetcode.com/problems/minimum-distance-between-three-equal-elements-ii/

Pattern: Consecutive equal indices minimize the triple span
Time: O(n)  Space: O(n)
A good triple uses three indices with the same value. Its
distance is abs(i-j) + abs(j-k) + abs(k-i). Return the
minimum distance, or -1 if no value appears three times.
n ≤ 1e5.

EN:
Collect the indices of each value in increasing order. For
three indices i < j < k the distance simplifies to
2 * (k - i), so the middle index does not change the
result. The smallest span for one value therefore comes
from three consecutive occurrences. Scan those windows of
three, keep the smallest distance, and return -1 when no
value appears three times.

UZ:
Har bir qiymat indekslarini o'sish tartibida yig'amiz.
i < j < k uchun masofa 2 * (k - i) ga soddalashadi,
shuning uchun o'rta indeks natijani o'zgartirmaydi. Bitta
qiymat uchun eng kichik oraliq ketma-ket uchta uchrashdan
keladi. Shu uchlik oynalarni ko'rib, eng kichik masofani
saqlaymiz va hech bir qiymat uch marta uchramasa -1
qaytaramiz.
"""

from typing import List


class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        pos = {}
        best = None
        for i, x in enumerate(nums):
            pos.setdefault(x, []).append(i)
        for idxs in pos.values():
            for i in range(len(idxs) - 2):
                dist = 2 * (idxs[i + 2] - idxs[i])
                if best is None or dist < best:
                    best = dist
        return -1 if best is None else best
