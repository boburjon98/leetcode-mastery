"""
3795. Minimum Subarray Length With Distinct Sum At Least K
https://leetcode.com/problems/minimum-subarray-length-with-distinct-sum-at-least-k/

Pattern: Sliding window on the sum of distinct values
Time: O(n)  Space: O(n)
Return the shortest subarray whose distinct values sum to at
least k, or -1. n ≤ 1e5.

EN:
Expand the right end and add a value to the distinct sum the
first time it enters the window. While the distinct sum is at
least k, record the window length and drop values from the left.
Remove a value from the distinct sum only when its last copy
leaves the window. Return -1 if no window reaches k.

UZ:
O'ng chegarani kengaytiramiz va qiymat oynaga birinchi marta
kirganda uni turli qiymatlar yig'indisiga qo'shamiz. Turli
qiymatlar yig'indisi kamida k bo'lguncha oyna uzunligini
yozamiz va chapdan qiymatlarni olib tashlaymiz. Qiymatni turli
yig'indidan faqat uning oxirgi nusxasi oynadan chiqqanda
ayiramiz. Hech bir oyna k ga yetmasa, -1 qaytaramiz.
"""

from typing import List


class Solution:
    def minLength(self, nums: List[int], k: int) -> int:
        freq = {}
        distinct = 0
        left = 0
        ans = len(nums) + 1
        for right, x in enumerate(nums):
            freq[x] = freq.get(x, 0) + 1
            if freq[x] == 1:
                distinct += x
            while distinct >= k and left <= right:
                ans = min(ans, right - left + 1)
                y = nums[left]
                freq[y] -= 1
                if freq[y] == 0:
                    distinct -= y
                left += 1
        return -1 if ans == len(nums) + 1 else ans
