"""
4039. Sum of Decoded Numbers
https://leetcode.com/problems/sum-of-decoded-numbers/

Pattern: Simulation + modular fast power
Time: O(n log M)  Space: O(1)
Decode width = last digit; split remaining digits into x, y; add x^y.

EN:
    For each num: width = num%10, d = num//10. x = first width digits of d,
    y = the rest. Accumulate pow(x, y, MOD). Sum modulo 10^9+7.

UZ:
Har bir num: width = num%10, d = num//10. x — d ning birinchi width ta
raqami, y — qolgani. pow(x, y, MOD) ni yig'amiz. Yig'indi 10^9+7 modulida.
"""

from typing import List


class Solution:
    def sumDecoded(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        ans = 0
        for num in nums:
            width = num % 10
            d = num // 10
            s = str(d)
            x = int(s[:width])
            y = int(s[width:])
            ans = (ans + pow(x, y, MOD)) % MOD
        return ans
