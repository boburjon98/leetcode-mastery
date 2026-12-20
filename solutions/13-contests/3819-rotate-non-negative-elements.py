"""
3819. Rotate Non Negative Elements
https://leetcode.com/problems/rotate-non-negative-elements/

Pattern: Collect non-negative values, rotate, and write them back
Time: O(n)  Space: O(n)
Rotate only the non-negative elements left by k, leaving every
negative element in place. n ≤ 1e5.

EN:
Record the indices of the non-negative values and copy those values
in order. Rotate that list left by k modulo its length, then write
the rotated values back into the recorded indices. Negative entries
stay unchanged.

UZ:
Manfiy bo'lmagan qiymatlarning indekslarini yozamiz va shu
qiymatlarni tartib bilan nusxalaymiz. Ro'yxatni uzunligiga nisbatan
k ga chapga aylantiramiz, so'ng aylangan qiymatlarni yozilgan
indekslarga qaytaramiz. Manfiy elementlar o'zgarmaydi.
"""

class Solution:
    def rotateElements(self, nums: list[int], k: int) -> list[int]:
        idx = [i for i, x in enumerate(nums) if x >= 0]
        m = len(idx)
        if m == 0:
            return nums
        vals = [nums[i] for i in idx]
        k %= m
        vals = vals[k:] + vals[:k]
        out = nums[:]
        for i, v in zip(idx, vals):
            out[i] = v
        return out
