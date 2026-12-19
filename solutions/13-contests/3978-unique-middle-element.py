"""
3978. Unique Middle Element
https://leetcode.com/problems/unique-middle-element/

Pattern: Count the middle value
Time: O(n)  Space: O(1)
Return whether the middle element of an odd-length array occurs
exactly once. n ≤ 100.

EN:
The middle index is n // 2. Count how many times that value appears
in the array. The answer is true only when the count is 1.

UZ:
O'rta indeks n // 2. Shu qiymat massivda necha marta uchrashini
sanaymiz. Javob faqat sanoq 1 bo'lganda true.
"""


class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        mid = nums[len(nums) // 2]
        return nums.count(mid) == 1
