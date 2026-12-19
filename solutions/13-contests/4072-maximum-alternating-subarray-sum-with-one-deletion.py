"""
4072. Maximum Alternating Subarray Sum With One Deletion
https://leetcode.com/problems/maximum-alternating-subarray-sum-with-one-deletion/

Pattern: Rolling DP — sign × deletion states
Time: O(n)  Space: O(1)

EN:
After optional one deletion, take a subarray and score + - + - ... on its
reindexed positions. dp[0][s] / dp[1][s]: best sum ending with sign s
(+ = 0, − = 1), deletion unused / used. Keep x with opposite sign from the
previous end, or start a new subarray on +. Deleting the previous element
lets current keep that previous sign (transition from the unused state of
the same sign). Track the global max over all four states.

UZ:
Ixtiyoriy bitta o'chirishdan so'ng subarray olib, qayta indekslanganda
+ - + - ... ball. dp[0][s] / dp[1][s]: s ishorasi bilan tugagan eng yaxshi
yig'indi (+=0, −=1), o'chirish ishlatilmagan / ishlatilgan. x ni oldingi
oxirning teskari ishorasi bilan saqlaymiz, yoki + da yangi subarray
boshlaymiz. Oldingini o'chirish — joriy o'sha ishorani meros qiladi
(ishlatilmagan holatdan). To'rt holatning global max i.
"""

from math import inf
from typing import List


class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        result = -inf
        # dp[deleted][sign]: 0 = ending with +, 1 = ending with −
        dp = [[-inf] * 2 for _ in range(2)]
        for x in nums:
            dp[1][:] = [
                max(dp[1][1] + x, dp[0][0]),
                max(dp[1][0] - x, dp[0][1]),
            ]
            dp[0][:] = [max(dp[0][1], 0) + x, dp[0][0] - x]
            result = max(result, max(dp[0]), max(dp[1]))
        return int(result)
