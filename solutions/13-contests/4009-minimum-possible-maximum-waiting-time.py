"""
4009. Minimum Possible Maximum Waiting Time
https://leetcode.com/problems/minimum-possible-maximum-waiting-time/

Pattern: Max served prefix (knapsack) + binary search on wait + DP
Time: O(n · R · F · log R)  Space: O(R · F)
R = max(demand) ≤ 20, F = fuel[0] ≤ 50, n ≤ 50.

EN:
    First maximize how many leading cars can be fueled at all (0/1 knapsack /
    subset of demands on dispenser 0, rest on 1). Then binary-search the max
    wait W. DP state (last dispenser, busy-gap of the other, fuel used on 0)
    advances car by car: stay on the same pump if previous service ≤ W, or
    switch if the gap ≤ W. Feasible iff some state survives the whole prefix.

UZ:
Avval nechta yetakchi mashina yoqilishi mumkinligini maksimallashtiramiz
(0-dispenserga demandlar to'plami / knapsack). Keyin max kutish W ni binary
search. Holat (oxirgi dispenser, ikkinchisining busy-gap, 0 da sarflangan
yoqilg'i): bir xil nasosda qolish (oldingi ≤ W) yoki almashtirish (gap ≤ W).
Butun prefix uchun biror holat yashasa — W mumkin.
"""

from typing import List


class Solution:
    def minMaxWaitingTime(self, demand: List[int], fuel: List[int]) -> int:
        def binary_search(left, right, check):
            while left <= right:
                mid = left + (right - left) // 2
                if check(mid):
                    right = mid - 1
                else:
                    left = mid + 1
            return left

        def find_max_served():
            dp = [False] * (fuel[0] + 1)
            dp[0] = True
            total = 0
            for i, x in enumerate(demand):
                new_dp = [False] * (fuel[0] + 1)
                for used0 in range(len(dp)):
                    if not dp[used0]:
                        continue
                    if used0 + x <= fuel[0]:
                        new_dp[used0 + x] = True
                    if (total - used0) + x <= fuel[1]:
                        new_dp[used0] = True
                if not any(new_dp):
                    return i
                dp = new_dp
                total += x
            return len(demand)

        def check(w):
            def update(last, gap, used0):
                if last == 0:
                    if used0 + demand[i] <= fuel[0]:
                        new_dp[last][gap][used0 + demand[i]] = True
                else:
                    if (total - used0) + demand[i] <= fuel[1]:
                        new_dp[last][gap][used0] = True

            dp = [
                [[False] * (fuel[0] + 1) for _ in range(mx + 1)] for _ in range(2)
            ]
            dp[0][0][0] = True
            total = 0
            for i in range(l):
                new_dp = [
                    [[False] * (fuel[0] + 1) for _ in range(mx + 1)]
                    for _ in range(2)
                ]
                for last in range(len(dp)):
                    for gap in range(len(dp[0])):
                        for used0 in range(len(dp[0][0])):
                            if not dp[last][gap][used0]:
                                continue
                            prev = demand[i - 1] if i - 1 >= 0 else 0
                            if prev <= w:
                                update(last, max(gap - prev, 0), used0)
                            if gap <= w:
                                update(last ^ 1, max(prev - gap, 0), used0)
                dp = new_dp
                total += demand[i]
            return any(x for matrix in dp for row in matrix for x in row)

        l = find_max_served()
        mx = max(demand)
        return binary_search(0, mx, check) if l else -1
