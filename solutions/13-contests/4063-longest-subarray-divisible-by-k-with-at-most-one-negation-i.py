"""
4063. Longest Subarray Divisible by K with At Most One Negation I
https://leetcode.com/problems/longest-subarray-divisible-by-k-with-at-most-one-negation-i/

Pattern: Expand windows; track 2x mod k (n ≤ 1000)
Time: O(n^2)  Space: O(n)
Harder twin 4064 needs O(n + k^2); here n is small.

EN:
Subarray sum S is valid if S ≡ 0 (mod k), or S − 2x ≡ 0 for some x inside
(negating x). For each left end, grow right: keep running sum S and the set
of (2 * nums[j] % k) seen in the window. Length is good when S % k == 0 or
that residue is in the set.

UZ:
Subarray yig'indisi S yaroqli agar S ≡ 0 (mod k), yoki oynadagi biror x uchun
S − 2x ≡ 0 (x ni inkor). Har chap uchdan o'ngni uzaytiramiz: S va oynadagi
(2*nums[j]%k) to'plamini saqlaymiz. S%k==0 yoki qoldiq to'plamda bo'lsa —
uzunlik yaxshi.
"""

from typing import List


class Solution:
    def longestSubarray(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            s = 0
            seen: set[int] = set()
            for j in range(i, n):
                s += nums[j]
                seen.add((2 * nums[j]) % k)
                if s % k == 0 or (s % k) in seen:
                    ans = max(ans, j - i + 1)
        return ans
