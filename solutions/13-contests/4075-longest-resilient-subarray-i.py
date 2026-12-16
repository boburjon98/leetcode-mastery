"""
4075. Longest Resilient Subarray I
https://leetcode.com/problems/longest-resilient-subarray-i/

Pattern: Congruent residue runs (two pointers)
Time: O(n)  Space: O(1)
n ≤ 2500.

EN:
Deleting any a_i must leave sum ≡ 0 (mod k) ⇒ every a_i ≡ sum (mod k), so all
share one residue r and (L-1)*r ≡ 0 (mod k). Equal residues form contiguous
runs; scan each run's growing length and keep the max L that satisfies the
congruence (L=1 always works).

UZ:
Har a_i o'chirilganda yig'indi ≡ 0 (mod k) ⇒ hammasi bir xil qoldiq r va
(L-1)*r ≡ 0 (mod k). Teng qoldiqlar ketma-ket run hosil qiladi; har running
o'suvchi uzunligini tekshirib, shartni qanoatlantiruvchi eng katta L ni
olamiz (L=1 doim yaroqli).
"""

from typing import List


class Solution:
    def resilientSubarray(self, nums: List[int], k: int) -> int:
        result = left = 0
        for right in range(len(nums)):
            if nums[left] % k != nums[right] % k:
                left = right
            if nums[left] * ((right - left + 1) - 1) % k == 0:
                result = max(result, right - left + 1)
        return result
