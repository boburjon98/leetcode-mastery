"""
3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/

Pattern: Longest non-decreasing runs from both sides
Time: O(n)  Space: O(n)
Replace at most one array value and return the longest
non-decreasing subarray that can result. n ≤ 1e5.

EN:
Compute, for each index, the longest non-decreasing run
ending there and the longest non-decreasing run starting
there. Without a replacement, the answer is the longest
ending run. A replacement at an endpoint can extend the
neighboring run by one. A replacement in the middle can
join the run ending just before it with the run starting
just after it, but only when those two neighbors are
already in non-decreasing order, because the replaced
value can sit between them.

UZ:
Har bir indeks uchun u yerda tugaydigan eng uzun
kamaymaydigan yugurishni va u yerdan boshlanadigan eng uzun
kamaymaydigan yugurishni hisoblaymiz. Almashtirishsiz javob
eng uzun tugash yugurishidir. Chetdagi almashtirish qo'shni
yugurishni birga uzaytirishi mumkin. O'rtadagi almashtirish
undan oldin tugaydigan yugurishni undan keyin boshlanadigan
yugurish bilan ulashi mumkin, lekin faqat shu ikki qo'shni
allaqachon kamaymaydigan tartibda bo'lsa, chunki
almashtirilgan qiymat ular orasida turishi mumkin.
"""

from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
        ans = max(left)
        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])
        return ans
