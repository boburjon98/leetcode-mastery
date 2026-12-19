"""
4140. Count Pairs With Equal Digit Sum and Index Gap
https://leetcode.com/problems/count-pairs-with-equal-digit-sum-and-index-gap/

Pattern: Sliding window / frequency of digit sums
Time: O(n log V)  Space: O(1) digit-sum domain (~82)

EN:
Need pairs (i,j) with j-i >= d and same digit sum. Sweep j left→right;
when j >= d, add digitSum(nums[j-d]) into a counter, then add count of
digitSum(nums[j]). That counts all earlier i <= j-d with matching sum.

UZ:
(j-i >= d) va bir xil raqamlar yig'indisi kerak. j ni chapdan o'ngga
yuritamiz; j >= d bo'lganda digitSum(nums[j-d]) ni hisoblagichga qo'shamiz,
so'ng digitSum(nums[j]) necha marta uchraganini qo'shamiz.
"""

from typing import List


class Solution:
    def countPairs(self, nums: List[int], d: int) -> int:
        def digit_sum(x: int) -> int:
            s = 0
            while x:
                s += x % 10
                x //= 10
            return s

        sums = [digit_sum(x) for x in nums]
        cnt = [0] * 82  # max digit sum for <=1e9 is 9*10=90, pad
        ans = 0
        for j, s in enumerate(sums):
            if j >= d:
                cnt[sums[j - d]] += 1
            ans += cnt[s]
        return ans
