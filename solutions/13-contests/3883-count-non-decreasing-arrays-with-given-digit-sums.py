"""
3883. Count Non Decreasing Arrays With Given Digit Sums
https://leetcode.com/problems/count-non-decreasing-arrays-with-given-digit-sums/

Pattern: Digit-sum buckets + prefix DP
Time: O(n · V)  Space: O(V)  (V = 5001 candidates)
Count non-decreasing arr[i] ∈ [0,5000] with digitSum(arr[i]) = digitSum[i].

EN:
    Precompute numbers 0..5000 by digit sum. DP over positions: for each
    candidate at i, sum ways from previous candidates ≤ current (two-pointer
    + prefix sums). Mod 10^9+7.

UZ:
0..5000 sonlarini raqam yig'indisiga guruhlaymiz. Har pozitsiyada oldingi
≤ joriy kandidatlar ways yig'indisini prefix + ikki ko'rsatkich bilan
hisoblaymiz. Mod 10^9+7.
"""

from typing import List

MOD = 10**9 + 7


def _digit_sum(x: int) -> int:
    s = 0
    while x:
        s += x % 10
        x //= 10
    return s


_BY_SUM: list[list[int]] = [[] for _ in range(51)]
for _x in range(5001):
    _BY_SUM[_digit_sum(_x)].append(_x)


class Solution:
    def countArrays(self, digitSum: List[int]) -> int:
        n = len(digitSum)
        curs = _BY_SUM[digitSum[0]]
        if not curs:
            return 0

        dp = [1] * len(curs)
        for i in range(1, n):
            prev = curs
            prev_dp = dp
            curs = _BY_SUM[digitSum[i]]
            if not curs:
                return 0

            pref = [0]
            for v in prev_dp:
                pref.append((pref[-1] + v) % MOD)

            dp = [0] * len(curs)
            j = 0
            for t, val in enumerate(curs):
                while j < len(prev) and prev[j] <= val:
                    j += 1
                dp[t] = pref[j]

        return sum(dp) % MOD
