"""
3957. Maximum Sum of M Non-Overlapping Subarrays II
https://leetcode.com/problems/maximum-sum-of-m-non-overlapping-subarrays-ii/

Pattern: Prefix + mono-deque DP + WQS (alien / Lagrange) binary search
Time: O(n log R)  Space: O(n)
n ≤ 1e5 — layered O(n*m) from 3956 is too slow.

EN:
Same goal as 3956 (1..m length-[l,r] subarrays, max sum) but n is large.
Penalize each chosen subarray by x and solve unconstrained DP with a mono
deque in O(n): value and count. If penalty 0 already uses ≤ m, done. Else
binary-search the smallest x whose optimal count is ≤ m (WQS / alien trick);
answer is adjusted_value + m*x. If no positive take exists, fall back to the
best single valid subarray.

UZ:
3956 bilan bir xil maqsad, lekin n katta. Har subarray uchun x jarima —
cheklovsiz DP ni mono deque bilan O(n) da (qiymat + soni). Jarima 0 da
soni ≤ m bo'lsa — tayyor. Aks holda soni ≤ m qiladigan eng kichik x ni
binary search (WQS); javob = adjusted + m*x. Hech narsa olinmasa — eng
yaxshi bitta subarray.
"""

import collections
from typing import List


class Solution:
    def maximumSum(self, nums: List[int], m: int, l: int, r: int) -> int:
        neg_inf = float("-inf")

        def binary_search(left, right, check):
            while left <= right:
                mid = left + (right - left) // 2
                if check(mid):
                    right = mid - 1
                else:
                    left = mid + 1
            return left

        def best_single():
            result = neg_inf
            dq: collections.deque[int] = collections.deque()
            for i in range(1, len(nums) + 1):
                j = i - l
                if j >= 0:
                    while dq and prefix[dq[-1]] >= prefix[j]:
                        dq.pop()
                    dq.append(j)
                while dq and dq[0] < i - r:
                    dq.popleft()
                if dq:
                    result = max(result, prefix[i] - prefix[dq[0]])
            return result

        def f(x):
            def better(v1, c1, v2, c2):
                return v1 > v2 or (v1 == v2 and c1 < c2)

            dp = [[0] * 2 for _ in range(len(nums) + 1)]
            dq: collections.deque[int] = collections.deque()
            for i in range(1, len(nums) + 1):
                j = i - l
                if j >= 0:
                    while dq and better(
                        dp[j][0] - prefix[j],
                        dp[j][1],
                        dp[dq[-1]][0] - prefix[dq[-1]],
                        dp[dq[-1]][1],
                    ):
                        dq.pop()
                    dq.append(j)
                while dq and dq[0] < i - r:
                    dq.popleft()
                dp[i] = dp[i - 1][:]
                if dq:
                    new_dp = [
                        (dp[dq[0]][0] - prefix[dq[0]]) + prefix[i] - x,
                        dp[dq[0]][1] + 1,
                    ]
                    if better(new_dp[0], new_dp[1], dp[i][0], dp[i][1]):
                        dp[i] = new_dp
            return dp[-1]

        prefix = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            prefix[i + 1] = prefix[i] + x

        single = best_single()
        dp, cnt = f(0)
        if not cnt:
            return int(single)
        if cnt <= m:
            return int(dp)
        mx = int(single)
        x = binary_search(1, mx, lambda pen: f(pen)[1] <= m)
        return int(f(x)[0] + m * x)
