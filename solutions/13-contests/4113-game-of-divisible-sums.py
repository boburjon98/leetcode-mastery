"""
4113. Game of Divisible Sums
https://leetcode.com/problems/game-of-divisible-sums/

Pattern: Game DP / memoized search on suffix
Time: O(n)  Space: O(n)

EN:
Both players maximize their own score; total of a suffix is fixed, so that is
the same as maximizing (my score − opponent). dfs(i) = best difference for the
player about to move on nums[i:]. Take one or two leftmost values: if the take
sum % 3 == 0 the turn flips → difference is s − dfs(next), else same player
continues → s + dfs(next). Answer is dfs(0).

UZ:
Ikkalasi ham o'z ballini maksimallashtiradi; suffix yig'indisi doimiy, demak
bu (mening ballim − raqib) ni maksimallashtirish bilan bir xil. dfs(i) —
nums[i:] da yurish navbati bo'lgan o'yinchi uchun eng yaxshi farq. Chapdan
1 yoki 2 ta olamiz: sum % 3 == 0 bo'lsa navbat almashadi → s − dfs(next),
aks holda shu o'yinchi davom etadi → s + dfs(next). Javob dfs(0).
"""

from functools import cache
from typing import List


class Solution:
    def maxDifference(self, nums: List[int]) -> int:
        n = len(nums)

        @cache
        def dfs(i: int) -> int:
            if i >= n:
                return 0
            x = nums[i]
            res = x - dfs(i + 1) if x % 3 == 0 else x + dfs(i + 1)
            if i + 1 < n:
                s = x + nums[i + 1]
                t = s - dfs(i + 2) if s % 3 == 0 else s + dfs(i + 2)
                res = max(res, t)
            return res

        return dfs(0)
