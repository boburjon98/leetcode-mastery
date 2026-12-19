"""
4114. Count Consistent Subarrays II
https://leetcode.com/problems/count-consistent-subarrays-ii/

Pattern: Monotonic stack / contribution of each minimum
Time: O(n)  Space: O(n)

EN:
AND of a window is always ≤ its min, and equals the min iff every element
contains every bit of that min. Attribute each consistent subarray to the
rightmost index i of its min x. Two stacks find: left = nearest left value
that misses a bit of x, right = nearest right equal-to-x or missing-bit value.
Contribute (i - left) * (right - i) subarrays that use i as that rightmost min.

UZ:
Oyna AND i har doim min dan katta emas; tenglik — har element min ning barcha
bitlarini saqlasa. Har consistent subarray ni uning min ning eng o'ng i
indeksiga bog'laymiz (x = nums[i]). Ikki stack: left — x bitini yo'qotgan eng
yaqin chap, right — x ga teng yoki bit yo'qotgan eng yaqin o'ng.
(i - left) * (right - i) ta subarray qo'shamiz.
"""

from typing import List


class Solution:
    def countConsistent(self, nums: List[int]) -> int:
        n = len(nums)
        left = [-1] * n
        stk: list[int] = []
        for i, x in enumerate(nums):
            while stk and (nums[stk[-1]] & x) == x:
                stk.pop()
            if stk:
                left[i] = stk[-1]
            stk.append(i)

        stk = []
        ans = 0
        for i in range(n - 1, -1, -1):
            x = nums[i]
            while stk and nums[stk[-1]] != x and (nums[stk[-1]] & x) == x:
                stk.pop()
            right = stk[-1] if stk else n
            stk.append(i)
            ans += (i - left[i]) * (right - i)
        return ans
