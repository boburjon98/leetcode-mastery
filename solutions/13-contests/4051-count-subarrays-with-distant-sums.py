"""
4051. Count Subarrays with Distant Sums
https://leetcode.com/problems/count-subarrays-with-distant-sums/

Pattern: Prefix sums + Fenwick (BIT) with coordinate compression
Time: O(n log n)  Space: O(n)

EN:
    Distant means |subarray_sum − goal| ≥ k. If k=0 every subarray qualifies.
    Otherwise, for each right endpoint, count earlier prefixes P[j] with
    P[i+1]−P[j] ≥ goal+k or ≤ goal−k (i.e. P[j] ≤ P[i+1]−(goal+k) or
    P[j] ≥ P[i+1]−(goal−k)). Compress prefix values and query those ranges
    with a Fenwick tree while scanning left→right.

UZ:
Distant: |subarray_sum − goal| ≥ k. k=0 da barcha subarraylar. Aks holda har
o'ng uchi uchun oldingi prefixlar P[j] ni sanaymiz: P[i+1]−P[j] ≥ goal+k yoki
≤ goal−k. Prefix qiymatlarini compress qilib, Fenwick bilan chap→o'ng
skanerlab shu oraliklarni so'raymiz.
"""

import bisect
from typing import List


class BIT:
    def __init__(self, n):
        self.bit = [0] * (n + 1)

    def add(self, i, val):
        i += 1
        while i < len(self.bit):
            self.bit[i] += val
            i += i & -i

    def query(self, i):
        i += 1
        ret = 0
        while i > 0:
            ret += self.bit[i]
            i -= i & -i
        return ret


class Solution:
    def distantSubarrays(self, nums: List[int], goal: int, k: int) -> int:
        if k == 0:
            return (len(nums) + 1) * len(nums) // 2
        prefix = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            prefix[i + 1] = prefix[i] + nums[i]
        vals = sorted(set(prefix))
        val_to_idx = {x: i for i, x in enumerate(vals)}
        bit = BIT(len(vals))
        bit.add(val_to_idx[0], 1)
        result = 0
        for i in range(len(nums)):
            result += bit.query(
                bisect.bisect_right(vals, prefix[i + 1] - (goal + k)) - 1
            )
            result += (i + 1) - bit.query(
                bisect.bisect_left(vals, prefix[i + 1] - (goal - k)) - 1
            )
            bit.add(val_to_idx[prefix[i + 1]], 1)
        return result
