"""
3712. Sum of Elements With Frequency Divisible by K
https://leetcode.com/problems/sum-of-elements-with-frequency-divisible-by-k/

Pattern: Frequency count, then sum qualifying occurrences
Time: O(n)  Space: O(n)
Return the sum of every occurrence of values whose frequency
is divisible by k, or 0 if none qualify. n, nums[i], k ≤ 100.

EN:
Count how often each value appears. Then add every array
element whose value appears a multiple of k times. A value
that qualifies contributes once for each of its occurrences.

UZ:
Har bir qiymat necha marta uchrashini sanaymiz. Keyin chastotasi
k ga bo'linadigan har bir massiv elementini qo'shamiz. Shartga
mos qiymat har bir uchrashi uchun bir marta hissa qo'shadi.
"""

from typing import List


class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        from collections import Counter
        freq = Counter(nums)
        return sum(x for x in nums if freq[x] % k == 0)
