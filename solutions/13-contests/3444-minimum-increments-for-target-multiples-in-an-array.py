"""
3444. Minimum Increments for Target Multiples in an Array
https://leetcode.com/problems/minimum-increments-for-target-multiples-in-an-array/

Pattern: LCM costs over target subsets, then knapsack DP
Time: O(n * 3^m)  Space: O(2^m)
Increment nums so every target value has at least one multiple
in the array. target length m ≤ 4, nums length ≤ 5e4.

EN:
Precompute the least common multiple of every subset of the
target. One array value can cover a subset by increasing to
the next multiple of that subset's LCM, or staying put if it
is already a multiple. Process the array values one by one.
For each already covered mask, try every nonempty subset of
the still uncovered targets and add the cost of assigning the
current value to that subset. The answer is the minimum cost
to cover every target.

UZ:
Targetning har bir qism to'plami uchun eng kichik umumiy
karralini oldindan hisoblaymiz. Bitta massiv qiymati shu qism
to'plamning EKUK ning keyingi karrasiga oshirish yoki allaqachon
karrali bo'lsa o'zgartirmaslik orqali qamrab olishi mumkin.
Massiv qiymatlarini birma-bir ko'rib chiqamiz. Allaqachon
qoplangan har bir niqob uchun hali qoplanmagan targetlarning
bo'sh bo'lmagan har bir qism to'plamini sinab, joriy qiymatni
shu to'plamga biriktirish narxini qo'shamiz. Javob barcha
targetlarni qoplashning eng kichik narxi.
"""

from typing import List


class Solution:
    def minimumIncrements(self, nums: List[int], target: List[int]) -> int:
        m = len(target)
        size = 1 << m
        lcm = [1] * size
        for mask in range(1, size):
            bit = mask & -mask
            i = bit.bit_length() - 1
            prev = lcm[mask ^ bit]
            a, b = prev, target[i]
            x, y = a, b
            while y:
                x, y = y, x % y
            lcm[mask] = a // x * b

        INF = 10**18
        dp = [INF] * size
        dp[0] = 0
        for v in nums:
            cost = [0] * size
            for mask in range(1, size):
                L = lcm[mask]
                r = v % L
                cost[mask] = 0 if r == 0 else L - r
            ndp = dp[:]
            for mask in range(size):
                if dp[mask] == INF:
                    continue
                remain = (size - 1) ^ mask
                sub = remain
                while sub:
                    ndp[mask | sub] = min(ndp[mask | sub], dp[mask] + cost[sub])
                    sub = (sub - 1) & remain
            dp = ndp
        return dp[size - 1]
