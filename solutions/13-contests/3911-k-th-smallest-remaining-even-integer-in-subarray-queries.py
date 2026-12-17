"""
3911. K-th Smallest Remaining Even Integer in Subarray Queries
https://leetcode.com/problems/k-th-smallest-remaining-even-integer-in-subarray-queries/

Pattern: Even positions + binary search on even rank
Time: O((n + q) log n)  Space: O(n)
nums strictly increasing; ki ≤ 1e9.

EN:
    Positive evens are 2,4,6,… (the m-th is 2m). For query [l,r,k], remove
    evens that appear in nums[l..r]. Collect even (index, value) pairs; for
    each query bisect the index window, then binary-search the smallest rank
    mid such that mid − (# removed evens ≤ 2·mid) ≥ k. Answer is 2·mid.

UZ:
Musbat juftlar 2,4,6,… (m-chisi 2m). So'rov [l,r,k] da nums[l..r] dagi
juftlarni olib tashlaymiz. Juft (indeks, qiymat) juftliklarini yig'ib, har
so'rovda indeks oynasini bisect qilamiz, keyin mid − (≤ 2·mid olib
tashlangan juftlar) ≥ k bo'ladigan eng kichik mid ni binary search.
Javob = 2·mid.
"""

from bisect import bisect_left, bisect_right
from typing import List


class Solution:
    def kthRemainingInteger(
        self, nums: List[int], queries: List[List[int]]
    ) -> List[int]:
        even_idx = []
        even_val = []
        for i, x in enumerate(nums):
            if x % 2 == 0:
                even_idx.append(i)
                even_val.append(x)

        ans = []
        for l, r, k in queries:
            lo = bisect_left(even_idx, l)
            hi = bisect_right(even_idx, r)
            removed = hi - lo
            left, right = k, k + removed
            while left < right:
                mid = (left + right) // 2
                cnt = bisect_right(even_val, 2 * mid, lo, hi) - lo
                if mid - cnt >= k:
                    right = mid
                else:
                    left = mid + 1
            ans.append(2 * left)
        return ans
