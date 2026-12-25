"""
3701. Compute Alternating Sum
https://leetcode.com/problems/compute-alternating-sum/

Pattern: Add even indices and subtract odd indices
Time: O(n)  Space: O(1)
The alternating sum adds nums[i] when i is even and subtracts
nums[i] when i is odd. n ≤ 100, nums[i] ≤ 100.

EN:
The definition already names the sign of every index. Walking
the array once and adding the value on an even index, or
subtracting it on an odd index, produces that sum directly.

UZ:
Ta'rif har bir indeksning ishorasini allaqachon aytadi.
Massivni bir marta yurib, juft indeksdagi qiymatni qo'shish
yoki toq indeksdagi qiymatni ayirish shu yig'indini bevosita
hosil qiladi.
"""


from typing import List


class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        total = 0
        for i, x in enumerate(nums):
            total += x if i % 2 == 0 else -x
        return total
