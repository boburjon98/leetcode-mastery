"""
3925. Concatenate Array With Reverse
https://leetcode.com/problems/concatenate-array-with-reverse/

Pattern: Append the reversed array
Time: O(n)  Space: O(n)
Build an array of length 2n: nums followed by nums reversed.
n ≤ 100.

EN:
The first half of the answer is nums itself. The second half is
the same values read from the end back to the start. Concatenate
those two sequences.

UZ:
Javobning birinchi yarmi nums ning o'zi. Ikkinchi yarmi xuddi shu
qiymatlarning oxiridan boshiga qarab o'qilgani. Shu ikki
ketma-ketlikni ulaymiz.
"""

from typing import List


class Solution:
    def concatWithReverse(self, nums: List[int]) -> List[int]:
        return nums + nums[::-1]
