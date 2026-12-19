"""
3878. Count Good Subarrays
https://leetcode.com/problems/count-good-subarrays/

Pattern: OR segments DP + last occurrence
Time: O(n · σ)  Space: O(σ)  (σ ≤ ~30 distinct OR values ending at i)
Good ⇔ subarray OR equals some element inside the subarray.

EN:
    Maintain compressed segments of (OR, leftmost index) for subarrays
    ending at i. Merging with nums[i] grows OR and collapses equal ORs.
    For each OR value ov spanning [L, prev), count positions where ov
    last appears in [L, hi] — those make the OR appear in the window.

UZ:
i da tugaydigan subarraylar uchun (OR, eng chap indeks) segmentlarini
siqib saqlaymiz. nums[i] bilan OR o'sadi, teng ORlar birlashadi. Har bir
ov uchun [L, prev) oralig'ida ov oxirgi marta [L, hi] da uchrasa, OR
oyna ichida bo'ladi — shularni sanaymiz.
"""

from typing import Dict, List, Tuple


class Solution:
    def countGoodSubarrays(self, nums: List[int]) -> int:
        ans = 0
        dp: List[Tuple[int, int]] = []
        last: Dict[int, int] = {}
        for i, v in enumerate(nums):
            last[v] = i
            new_dp = [(v, i)]
            for ov, L in dp:
                nov = ov | v
                if new_dp[-1][0] == nov:
                    new_dp[-1] = (nov, L)
                else:
                    new_dp.append((nov, L))
            dp = new_dp
            prev = i + 1
            for ov, L in dp:
                p = last.get(ov, -1)
                hi = prev - 1
                if p >= L:
                    ans += min(hi, p) - L + 1
                prev = L
        return ans
