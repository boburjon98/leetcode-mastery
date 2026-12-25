"""
3927. Minimize Array Sum Using Divisible Replacements
https://leetcode.com/problems/minimize-array-sum-using-divisible-replacements/

Pattern: Sieve min divisor present in nums
Time: O(M log M)  Space: O(M)  (M = max(nums) ≤ 1e5)
Each x becomes min{y in nums | y divides x}; replacements only shrink values.

EN:
    Mark which values appear. For each present d, walk multiples m and keep
    the smallest present divisor of m. Sum those finals.

UZ:
Qaysi qiymatlar borligini belgilaymiz. Har present d uchun m = d, 2d, …
bo'ylab eng kichik present bo'luvchini saqlaymiz. Yakuniy yig'indi.
"""

from typing import List


class Solution:
    def minArraySum(self, nums: List[int]) -> int:
        M = max(nums)
        present = [False] * (M + 1)
        for x in nums:
            present[x] = True
        INF = M + 1
        min_div = [INF] * (M + 1)
        for d in range(1, M + 1):
            if not present[d]:
                continue
            for m in range(d, M + 1, d):
                if d < min_div[m]:
                    min_div[m] = d
        return sum(min_div[x] for x in nums)
