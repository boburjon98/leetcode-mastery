"""
3964. Minimum Lights to Illuminate a Road
https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/

Pattern: Difference array + greedy gaps
Time: O(n)  Space: O(n)
Existing bulbs cover [i−v, i+v]; new bulbs cover ±1. Fill dark runs.

EN:
    Diff-array mark coverage from working bulbs. Scan uncovered gaps:
    each new bulb lights three consecutive dark cells, so place at the
    second cell of the remaining gap and jump past its coverage.

UZ:
Diff-array bilan mavjud lampalar qamrovini belgilaymiz. Qorong'u
oraliqlarni skan qilamiz: yangi lampa 3 ta qorong'u katakni yoritadi,
shuning uchun oraliqning ikkinchi katakchasiga qo'yib, qamrovdan
o'tib ketamiz.
"""

from typing import List


class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                L, R = max(0, i - v), min(n - 1, i + v)
                diff[L] += 1
                diff[R + 1] -= 1

        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0

        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
                continue
            place = min(n - 1, i + 1)
            ans += 1
            R = min(n - 1, place + 1)
            i = R + 1
        return ans
