"""
3982. Sum of Integers with Maximum Digit Range
https://leetcode.com/problems/sum-of-integers-with-maximum-digit-range/

Pattern: Digit range scan
Time: O(n · d)  Space: O(n)
Sum the numbers whose largest digit minus smallest digit is maximal.
n ≤ 100, values ≤ 1e5.

EN:
The digit range of a number is its largest digit minus its smallest
digit. Compute that range for every number, take the maximum range,
and add every number whose range equals that maximum.

UZ:
Sonning raqam oralig'i uning eng katta raqami minus eng kichik
raqami. Har son uchun shu oraliqni hisoblaymiz, eng katta oraliqni
olamiz va oralig'i shu maksimumga teng har sonni qo'shamiz.
"""


class Solution:
    def maxDigitRange(self, nums: list[int]) -> int:
        def digit_range(x):
            s = str(x)
            return int(max(s)) - int(min(s))

        ranges = [digit_range(x) for x in nums]
        best = max(ranges)
        return sum(x for x, r in zip(nums, ranges) if r == best)
