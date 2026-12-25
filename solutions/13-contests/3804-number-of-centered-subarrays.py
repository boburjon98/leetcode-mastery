"""
3804. Number of Centered Subarrays
https://leetcode.com/problems/number-of-centered-subarrays/

Pattern: Expand each left end, test sum membership
Time: O(n^2)  Space: O(n)
A subarray is centered when its sum equals at least one of its
elements. Return how many such subarrays exist. n ≤ 500.

EN:
Fix every left index and grow the right index one step at a
time. Keep the running sum and the set of values seen in the
current window. Whenever the sum is already in that set, the
window is centered and the answer increases by one. Single
elements always count because the sum equals the only value.

UZ:
Har bir chap indeksni mahkamlab, o'ng indeksni bir qadamdan
oshiramiz. Joriy yig'indi va oynadagi qiymatlar to'plamini
saqlaymiz. Yig'indi shu to'plamda bo'lsa, oyna markazlashgan
va javob birga oshadi. Bitta elementli oynalar har doim
hisoblanadi, chunki yig'indi yagona qiymatga teng.
"""

from typing import List


class Solution:
    def centeredSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            total = 0
            seen = set()
            for j in range(i, n):
                total += nums[j]
                seen.add(nums[j])
                if total in seen:
                    ans += 1
        return ans
