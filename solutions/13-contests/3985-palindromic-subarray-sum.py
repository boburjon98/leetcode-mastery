"""
3985. Palindromic Subarray Sum
https://leetcode.com/problems/palindromic-subarray-sum/

Pattern: Manacher on array values + prefix sums
Time: O(n)  Space: O(n)
n ≤ 1e5; all nums[i] > 0 so longest palindrome at a center has max sum.

EN:
A palindromic subarray reads the same forward/backward as values. Expand every
odd/even center with Manacher (separators between elements). With positive
entries the best sum at a center is its longest radius; evaluate each via
prefix sums and take the global max (single elements always count).

UZ:
Palindromik subarray qiymatlar bo'yicha oldinga/orqaga bir xil. Har markazni
Manacher bilan kengaytiramiz (elementlar orasiga ajratgich). Musbat
elementlarda markazdagi eng uzun radius — eng katta yig'indi; prefix sum bilan
hisoblab, global max (yakka elementlar ham).
"""

from typing import List


class Solution:
    def getSum(self, nums: List[int]) -> int:
        def manacher(s: List[int]) -> List[int]:
            ret = [-1]
            for x in s:
                ret.append(-2)
                ret.append(x)
            ret.append(-2)
            ret.append(-3)
            p = [0] * len(ret)
            c = r = 0
            for i in range(1, len(ret) - 1):
                i_mirror = 2 * c - i
                if r > i:
                    p[i] = min(r - i, p[i_mirror])
                while ret[i + 1 + p[i]] == ret[i - 1 - p[i]]:
                    p[i] += 1
                if i + p[i] > r:
                    c, r = i, i + p[i]
            return p

        prefix = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            prefix[i + 1] = prefix[i] + x
        p = manacher(nums)
        return max(
            prefix[(i + p[i]) // 2] - prefix[(i - p[i]) // 2]
            for i in range(1, len(p) - 1)
        )
