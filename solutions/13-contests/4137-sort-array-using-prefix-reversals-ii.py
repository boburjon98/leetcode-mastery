"""
4137. Sort Array Using Prefix Reversals II
https://leetcode.com/problems/sort-array-using-prefix-reversals-ii/

Pattern: Dijkstra on permutation graph
Time: O(n! * m * log(n!))  Space: O(n * n!)
n <= 8, so n! states fit.

EN:
Each allowed prefix reverse is a weighted edge between permutations.
Shortest path from nums to sorted order = min cost. Positive weights → Dijkstra.
Unreachable → -1.

UZ:
Har ruxsat etilgan prefix reverse — permutatsiyalar orasidagi vaznli qirra.
nums dan tartiblangan holatgacha eng qisqa yo'l = min narx.
Musbat vazn → Dijkstra. Yetib bo'lmasa → -1.
"""

from heapq import heappop, heappush
from math import inf
from typing import List


class Solution:
    def sortArray(self, nums: List[int], pre: List[int], cost: List[int]) -> int:
        start = tuple(nums)
        target = tuple(range(len(nums)))
        dist = {start: 0}
        pq = [(0, start)]

        while pq:
            d, x = heappop(pq)
            if d > dist[x]:
                continue
            if x == target:
                return d
            for k, w in zip(pre, cost):
                y = x[:k][::-1] + x[k:]
                nd = d + w
                if nd < dist.get(y, inf):
                    dist[y] = nd
                    heappush(pq, (nd, y))
        return -1
