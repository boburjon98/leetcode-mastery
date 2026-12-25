"""
4010. Maximize Pair Strength Using GCD
https://leetcode.com/problems/maximize-pair-strength-using-gcd/

Pattern: Brute pair enumeration + Euclidean GCD
Time: O(n^2 log M)  Space: O(1)
n ≤ 2000 → ~2e6 pairs.

EN:
Strength of (i, j) is (a*b) / gcd(a,b)^2 = (a/g)*(b/g). Enumerate every
unordered pair, take the max. Integer division after canceling g avoids
overflow concerns in languages with fixed ints; Python is fine either way.

UZ:
(i,j) kuchi (a*b)/gcd(a,b)^2 = (a/g)*(b/g). Barcha juftliklarni ko'rib
chiqamiz, maksimumni olamiz. g ni oldindan qisqartirish — xavfsizroq.
"""

from math import gcd
from typing import List


class Solution:
    def maxPairStrength(self, nums: List[int]) -> int:
        ans = 0
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                g = gcd(nums[i], nums[j])
                ans = max(ans, (nums[i] // g) * (nums[j] // g))
        return ans
