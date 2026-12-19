"""
3801. Minimum Cost to Merge Sorted Lists
https://leetcode.com/problems/minimum-cost-to-merge-sorted-lists/

Pattern: Bitmask DP on merge subsets
Time: O(3^n · L)  Space: O(2^n · L)  (n ≤ 12, L total length)
Merge cost = len(a)+len(b)+|median(a)−median(b)|; even length → left median.

EN:
    A subset of lists has a unique merged array. Precompute length and left
    median for every mask by merging the lowest bit with the rest. DP: split
    mask into two nonempty submasks, add both DPs plus the merge cost.

UZ:
Har lists to'plami noyob merge beradi. Har mask uchun uzunlik va chap
medianani pastki bit + qolganini merge qilib oldindan hisoblaymiz. DP:
maskni ikki bo'sh bo'lmagan submaskka bo'lib, cost qo'shamiz.
"""

from typing import List


class Solution:
    def minMergeCost(self, lists: List[List[int]]) -> int:
        n = len(lists)
        N = 1 << n
        els: list[list[int] | None] = [None] * N
        med = [0] * N
        length = [0] * N
        els[0] = []

        for mask in range(1, N):
            lsb = mask & -mask
            i = lsb.bit_length() - 1
            prev = mask ^ lsb
            a = els[prev]
            b = lists[i]
            merged: list[int] = []
            p = q = 0
            while p < len(a) and q < len(b):
                if a[p] <= b[q]:
                    merged.append(a[p])
                    p += 1
                else:
                    merged.append(b[q])
                    q += 1
            merged.extend(a[p:])
            merged.extend(b[q:])
            els[mask] = merged
            length[mask] = len(merged)
            med[mask] = merged[(len(merged) - 1) // 2]

        INF = 10**18
        dp = [INF] * N
        for i in range(n):
            dp[1 << i] = 0
        for mask in range(1, N):
            if mask & (mask - 1) == 0:
                continue
            sub = (mask - 1) & mask
            while sub:
                other = mask ^ sub
                val = (
                    dp[sub]
                    + dp[other]
                    + length[sub]
                    + length[other]
                    + abs(med[sub] - med[other])
                )
                if val < dp[mask]:
                    dp[mask] = val
                sub = (sub - 1) & mask
        return dp[N - 1]
