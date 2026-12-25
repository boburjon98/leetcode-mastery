"""
4097. Minimum Value of Merged Integers
https://leetcode.com/problems/minimum-value-of-merged-integers/

Pattern: Fixed pairwise digit concatenation
Time: O(n)  Space: O(1)
Merge nums[0] with nums[1], nums[2] with nums[3], and so on; return the
minimum merged integer. n is even and n ≤ 100.

EN:
The pairs are fixed by index, so walk the array with step 2. Concatenate
the decimal digits of nums[i] and nums[i + 1], convert that string back
to an integer, and keep the smallest value seen.

UZ:
Juftliklar indeks bo'yicha belgilangan, shuning uchun massivni 2 qadam
bilan yuramiz. nums[i] va nums[i + 1] raqamlarini ulab, satrni butun
songa aylantiramiz va eng kichik qiymatni saqlaymiz.
"""

from typing import List


class Solution:
    def minMergedInteger(self, nums: List[int]) -> int:
        best = 10**18
        for i in range(0, len(nums), 2):
            best = min(best, int(str(nums[i]) + str(nums[i + 1])))
        return best
