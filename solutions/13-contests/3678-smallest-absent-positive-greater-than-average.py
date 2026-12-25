"""
3678. Smallest Absent Positive Greater Than Average
https://leetcode.com/problems/smallest-absent-positive-greater-than-average/

Pattern: Scan upward from 1 past the average and present values
Time: O(n + m)  Space: O(n)
Return the smallest positive integer that is absent from nums and
strictly greater than the average of nums. n ≤ 100 and values are
between -100 and 100, so the answer is small.

EN:
Store the values in a set and start at 1. Keep increasing the
candidate while it is not strictly greater than the average, or while
it is already present. The first candidate that passes both checks is
the answer.

UZ:
Qiymatlarni to'plamga joylab, 1 dan boshlaymiz. Nomzod o'rtachadan
qat'iy katta bo'lmaguncha yoki u allaqachon bor bo'lguncha oshiramiz.
Ikkala tekshiruvdan o'tgan birinchi nomzod javobdir.
"""


class Solution:
    def smallestAbsent(self, nums: list[int]) -> int:
        avg = sum(nums) / len(nums)
        present = set(nums)
        x = 1
        while x <= avg or x in present:
            x += 1
        return x
