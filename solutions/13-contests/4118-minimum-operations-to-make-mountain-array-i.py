"""
4118. Minimum Operations to Make Mountain Array I
https://leetcode.com/problems/minimum-operations-to-make-mountain-array-i/

Pattern: Prefix/suffix DP on values (prefix-min optimized)
Time: O(n * U)  Space: O(n * U)
U = max(nums) + n - 2

EN:
Optimal mountain values never need to exceed U. f[i][v] = min ops to make the
first i elements strictly increasing ending at v; walk v ascending and keep a
running min of f[i-1][0..v-1]. Same DP on the reversed array covers the
decreasing right side. For each peak index and peak value v, combine left +
right costs and subtract the peak adjustment once (it was counted twice).

UZ:
Optimal mountain qiymatlari U dan oshishi shart emas. f[i][v] — dastlabki i
elementni v da tugaydigan qat'iy o'suvchi qilishning min ops; v ni oshirib
f[i-1] ning prefiks minini saqlaymiz. Teskari massivda xuddi shu DP — o'ng
tomon (kamayuvchi). Har peak indeks/qiymat uchun chap+o'ng ni qo'shib,
peak tuzatishini bir marta ayiramiz (ikki marta hisoblangan).
"""

from math import inf
from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 3:
            return -1
        U = max(nums) + n - 2

        def build(arr: List[int]) -> List[List[float]]:
            f = [[inf] * (U + 1) for _ in range(n + 1)]
            f[0] = [0] * (U + 1)
            for i, x in enumerate(arr, 1):
                pre_min = inf
                for v in range(i, U + 1):
                    pre_min = min(pre_min, f[i - 1][v - 1])
                    f[i][v] = pre_min + abs(x - v)
            return f

        pre = build(nums)
        suf = build(nums[::-1])[::-1]
        ans = inf
        for i in range(2, n):
            x = nums[i - 1]
            for v in range(max(i, n - i + 1), U + 1):
                ans = min(ans, pre[i][v] + suf[i - 1][v] - abs(x - v))
        return -1 if ans == inf else int(ans)
