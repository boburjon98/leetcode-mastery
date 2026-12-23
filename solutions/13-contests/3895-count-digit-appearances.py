"""
3895. Count Digit Appearances
https://leetcode.com/problems/count-digit-appearances/

Pattern: Count a digit inside each decimal representation
Time: O(total digits)  Space: O(1)
Return how many times digit appears across the decimal writings
of every value in nums. n ≤ 1000, nums[i] ≤ 1e6, digit in 0..9.

EN:
Convert the target digit to a character. For each number, count
how many times that character appears in its decimal string, and
add those counts.

UZ:
Maqsad raqamni belgiga aylantiramiz. Har bir son uchun shu belgi
uning o'nlik yozuvida necha marta uchrashini sanaymiz va shu
sonlarni qo'shamiz.
"""

from typing import List


class Solution:
    def countDigitOccurrences(self, nums: List[int], digit: int) -> int:
        d = str(digit)
        return sum(str(x).count(d) for x in nums)
