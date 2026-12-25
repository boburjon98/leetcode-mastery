"""
3471. Find the Largest Almost Missing Integer
https://leetcode.com/problems/find-the-largest-almost-missing-integer/

Pattern: Count values across windows of size k
Time: O(n * k)  Space: O(n)
An integer is almost missing when it appears in exactly
one subarray of length k. Return the largest such integer,
or -1 if none exists. n ≤ 50.

EN:
Slide a window of length k across the array. Inside each
window, count every distinct value once, so a repeated
value inside the same window does not inflate the count.
After every window is counted, keep the largest value
whose count is exactly 1. If no value has count 1, return
-1.

UZ:
Uzunligi k bo'lgan oynani massiv bo'ylab siljitamiz. Har
bir oynada har bir noyob qiymatni bir marta sanaymiz,
shuning uchun bir oynadagi takror qiymat hisobni
oshirmaydi. Barcha oynalar sanalgach, hisobi aynan 1
bo'lgan eng katta qiymatni saqlaymiz. Hisobi 1 bo'lgan
qiymat bo'lmasa, -1 qaytaramiz.
"""

from typing import List


class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        n = len(nums)
        count = {}
        for i in range(n - k + 1):
            for x in set(nums[i:i + k]):
                count[x] = count.get(x, 0) + 1
        ans = -1
        for x, c in count.items():
            if c == 1:
                ans = max(ans, x)
        return ans
