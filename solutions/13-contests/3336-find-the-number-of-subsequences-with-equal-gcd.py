"""
3336. Find the Number of Subsequences With Equal GCD
https://leetcode.com/problems/find-the-number-of-subsequences-with-equal-gcd/

Pattern: DP over the two subsequence GCDs
Time: O(n * M^2)  Space: O(M^2)
Count ordered pairs of non-empty disjoint subsequences whose
GCDs are equal. Answer modulo 1e9+7. n ≤ 200, nums[i] ≤ 200.

EN:
Process the values from left to right. For each value, a pair
can place it in the first subsequence, place it in the second,
or leave it out. Placing it updates that subsequence GCD. Store
the number of ways for every pair of current GCDs, using 0 for
a subsequence that is still empty. At the end, add the ways
where both GCDs are equal and nonzero. Each index is offered to
at most one subsequence, so the subsequences stay disjoint.

UZ:
Qiymatlarni chapdan o'ngga ko'rib chiqamiz. Har bir qiymatni
juftlik birinchi ketma-ketlikka qo'yishi, ikkinchisiga qo'yishi
yoki tashlab ketishi mumkin. Qo'yish shu ketma-ketlikning EKUB
ini yangilaydi. Hali bo'sh ketma-ketlik uchun 0 ishlatib, joriy
EKUB juftliklarining usullar sonini saqlaymiz. Oxirida ikkala
EKUB teng va noldan farqli bo'lgan usullarni qo'shamiz. Har bir
indeks ko'pi bilan bitta ketma-ketlikka beriladi, shuning uchun
ketma-ketliklar kesishmaydi.
"""

from typing import List
import math


class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        MAX = 200
        dp = [[0] * (MAX + 1) for _ in range(MAX + 1)]
        dp[0][0] = 1
        for value in nums:
            ndp = [row[:] for row in dp]
            for g1 in range(MAX + 1):
                for g2 in range(MAX + 1):
                    ways = dp[g1][g2]
                    if not ways:
                        continue
                    ng1 = math.gcd(g1, value)
                    ndp[ng1][g2] = (ndp[ng1][g2] + ways) % MOD
                    ng2 = math.gcd(g2, value)
                    ndp[g1][ng2] = (ndp[g1][ng2] + ways) % MOD
            dp = ndp
        ans = 0
        for g in range(1, MAX + 1):
            ans = (ans + dp[g][g]) % MOD
        return ans
