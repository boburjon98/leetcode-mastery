"""
4011. Count Subarrays With Even Odd Ratio I
https://leetcode.com/problems/count-subarrays-with-even-odd-ratio-i/

Pattern: Enumerate subarrays and compare even/odd counts
Time: O(n^2)  Space: O(1)
A subarray is valid when it has at least one odd value and
even/odd ≤ a/b. Count those subarrays. n ≤ 1000.

EN:
Fix the left end and extend the right end, counting even and odd
values along the way. When the subarray has an odd value and the
even count times b is at most a times the odd count, the ratio is
within the limit, so the subarray is counted.

UZ:
Chap uchni belgilab, o'ng uchni uzaytiramiz va yo'lda juft hamda
toq qiymatlarni sanaymiz. Qism massivda toq qiymat bo'lsa va juftlar
sonining b ga ko'paytmasi a ning toqlar soniga ko'paytmasidan
oshmasa, nisbat chegaradan chiqmaydi, shuning uchun qism massiv
sanaladi.
"""

from typing import List


class Solution:
    def countRatioSubarrays(self, nums: List[int], a: int, b: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            even = odd = 0
            for j in range(i, n):
                if nums[j] % 2 == 0:
                    even += 1
                else:
                    odd += 1
                if odd > 0 and even * b <= a * odd:
                    ans += 1
        return ans
