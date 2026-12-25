"""
3637. Trionic Array I
https://leetcode.com/problems/trionic-array-i/

Pattern: Enumerate the two turning indices
Time: O(n^3)  Space: O(1)
An array is trionic when it strictly increases, then strictly
decreases, then strictly increases. n ≤ 100.

EN:
Try every pair of turning indices p and q with 0 < p < q < n - 1.
The array is trionic for that pair when nums[0..p] strictly
increases, nums[p..q] strictly decreases, and nums[q..n-1] strictly
increases. Return true on the first pair that works, and false if
no pair works.

UZ:
0 < p < q < n - 1 shartidagi har bir burilish indekslari juftini
sinaymiz. Shu juftlik uchun nums[0..p] qat'iy o'ssa, nums[p..q]
qat'iy kamaysa va nums[q..n-1] qat'iy o'ssa, massiv trionikdir.
Ishlaydigan birinchi juftlikda true, hech biri ishlamasa false
qaytaramiz.
"""

from typing import List


class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        n = len(nums)
        for p in range(1, n - 1):
            for q in range(p + 1, n - 1):
                if all(nums[i] < nums[i + 1] for i in range(p)) and all(nums[i] > nums[i + 1] for i in range(p, q)) and all(nums[i] < nums[i + 1] for i in range(q, n - 1)):
                    return True
        return False
