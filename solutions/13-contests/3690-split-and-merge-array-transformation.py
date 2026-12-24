"""
3690. Split and Merge Array Transformation
https://leetcode.com/problems/split-and-merge-array-transformation/

Pattern: Shortest path over array states by moving one subarray
Time: O(n! * n^3)  Space: O(n! * n)
One operation cuts out a contiguous block and inserts that
block, unchanged, at another position. n ≤ 6.

EN:
nums2 is a permutation of nums1, and n is at most 6, so every
reachable array can be searched. Start from nums1. From a
state, try every subarray, remove it, and insert it at every
other position of the remaining array. Each new array is one
operation farther. Breadth-first search returns the first time
nums2 appears, which is the minimum number of operations. If
the arrays are already equal, the answer is 0.

UZ:
nums2 nums1 ning permutatsiyasi va n ko'pi bilan 6, shuning
uchun yetib boriladigan har bir massivni qidirish mumkin.
nums1 dan boshlaymiz. Holatdan har bir qism massivni olib,
qolgan massivning boshqa har bir joyiga qo'yamiz. Har bir yangi
massiv bitta amal uzoqroq. Kenglik bo'yicha qidiruv nums2
birinchi marta paydo bo'lgan masofani qaytaradi, bu eng kam
amallar soni. Massivlar allaqachon teng bo'lsa, javob 0.
"""

from typing import List
from collections import deque


class Solution:
    def minSplitMerge(self, nums1: List[int], nums2: List[int]) -> int:
        start = tuple(nums1)
        target = tuple(nums2)
        if start == target:
            return 0
        n = len(start)
        q = deque([(start, 0)])
        seen = {start}
        while q:
            cur, dist = q.popleft()
            for left in range(n):
                for right in range(left, n):
                    block = cur[left:right + 1]
                    rest = cur[:left] + cur[right + 1:]
                    for pos in range(len(rest) + 1):
                        nxt = rest[:pos] + block + rest[pos:]
                        if nxt in seen:
                            continue
                        if nxt == target:
                            return dist + 1
                        seen.add(nxt)
                        q.append((nxt, dist + 1))
        return -1
