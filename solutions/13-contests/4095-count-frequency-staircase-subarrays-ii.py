"""
4095. Count Frequency Staircase Subarrays II
https://leetcode.com/problems/count-frequency-staircase-subarrays-ii/

Pattern: Enumerate left + early-break frequency check
Time: O(n^2) worst, early cuts in practice  Space: O(n)

EN:
Fix left endpoint i and grow right. The j-th new value (by first sighting)
must appear exactly j times. Track assigned rank, live counts, and a deficit
D = how many more hits we still need. D == 0 means the window is a staircase.
Break when a value overshoots its rank, when remaining length cannot fit
1+2+...+m, or when a fresh value lacks enough later occurrences.

UZ:
Chap uch i ni mahkamlab o'ngga o'stiramiz. Birinchi ko'rinish tartibidagi
j-chi yangi qiymat aniq j marta chiqishi kerak. Rank, joriy son va D
(hali yetishmayotgan uchrashuvlar) ni kuzatamiz. D == 0 — oynada staircase.
Qiymat rankdan oshsa, qolgan uzunlik 1+2+...+m ga yetmasa, yoki yangi
qiymatning keyingi uchrashuvlari kam bo'lsa — to'xtaymiz.
"""

from typing import List


class Solution:
    def countStaircase(self, nums: List[int]) -> int:
        n = len(nums)
        occ = [0] * n
        seen: dict[int, int] = {}
        for i in range(n - 1, -1, -1):
            v = nums[i]
            seen[v] = seen.get(v, 0) + 1
            occ[i] = seen[v]

        ans = 0
        for i in range(n):
            idx: dict[int, int] = {}
            cnt: dict[int, int] = {}
            m = 0
            deficit = 0
            rem = n - i
            for r in range(i, n):
                v = nums[r]
                if v not in idx:
                    m += 1
                    if m * (m + 1) // 2 > rem or occ[r] < m:
                        break
                    idx[v] = m
                    cnt[v] = 1
                    deficit += m - 1
                else:
                    c = cnt[v] + 1
                    if c > idx[v]:
                        break
                    cnt[v] = c
                    deficit -= 1
                if deficit == 0:
                    ans += 1
        return ans
