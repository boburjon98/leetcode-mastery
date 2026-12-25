"""
4134. K-Step Array Simulation
https://leetcode.com/problems/k-step-array-simulation/

Pattern: Direct simulation (simultaneous neighbor updates)
Time: O(n k)  Space: O(n)

EN:
Keep a working copy `updated`. Each step reads only the previous `nums`: if
nums[i] > left neighbor, bump updated[i]; if nums[i] <= right neighbor, drop
updated[i]. Both can fire. Then copy updated back into nums. Repeat k times.

UZ:
`updated` nusxasini saqlaymiz. Har qadam faqat oldingi `nums` ni o'qiydi:
chap qo'shnidan katta bo'lsa +1, o'ng qo'shnidan kichik/teng bo'lsa -1.
Ikkalasi birga ham ishlashi mumkin. Keyin updated ni nums ga yozamiz. k marta.
"""

from typing import List


class Solution:
    def simulateArray(self, nums: List[int], k: int) -> List[int]:
        updated = nums[:]
        n = len(nums)
        for _ in range(k):
            for i in range(n):
                if i > 0 and nums[i] > nums[i - 1]:
                    updated[i] += 1
                if i < n - 1 and nums[i] <= nums[i + 1]:
                    updated[i] -= 1
            nums = updated[:]
        return nums
