"""
3969. Valid Subarrays With Matching Sum Digits I
https://leetcode.com/problems/valid-subarrays-with-matching-sum-digits-i/

Pattern: O(n²) subarray enumeration
Time: O(n²)  Space: O(1)
Count subarrays whose sum starts and ends with digit x.

EN:
    Fix left end, grow right while accumulating sum. Last digit is s%10;
    first digit via repeated //10. Count when both equal x. n≤1500 fits.

UZ:
Chap uchni fix qilib o'ngni oshirib sum yig'amiz. Oxirgi raqam s%10;
birinchi raqam //10 bilan. Ikkalasi ham x bo'lsa sanaymiz. n≤1500 yetadi.
"""

from typing import List


class Solution:
    def countValidSubarrays(self, nums: List[int], x: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s % 10 == x:
                    t = s
                    while t >= 10:
                        t //= 10
                    if t == x:
                        ans += 1
        return ans
