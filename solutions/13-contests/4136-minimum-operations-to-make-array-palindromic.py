"""
4136. Minimum Operations to Make Array Palindromic
https://leetcode.com/problems/minimum-operations-to-make-array-palindromic/

Pattern: Union-Find on values
Time: O(n α(n))  Space: O(n)

EN:
One op replaces every occurrence of x with y. For a palindrome, each pair
nums[i], nums[n-1-i] must share one value. Unequal pairs force merges of
value components; a component of s values needs s-1 merges. Count merges
with union-find (hash map parents).

UZ:
Bir operatsiya x ning barcha uchrashuvlarini y ga almashtiradi. Palindrom
uchun har juft nums[i], nums[n-1-i] bir xil qiymatga kelishi kerak.
Teng bo'lmagan juftlar qiymat komponentlarini birlashtiradi; s ta qiymatli
komponentga s-1 merge kerak. Union-find (hash parent) bilan sanaymiz.
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        parent: dict[int, int] = {}

        def find(x: int) -> int:
            if x not in parent:
                parent[x] = x
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = 0
        n = len(nums)
        for i in range(n // 2):
            x, y = nums[i], nums[n - 1 - i]
            if x == y:
                continue
            px, py = find(x), find(y)
            if px != py:
                parent[px] = py
                ans += 1
        return ans
