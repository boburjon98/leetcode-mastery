"""
3769. Sort Integers by Binary Reflection
https://leetcode.com/problems/sort-integers-by-binary-reflection/

Pattern: Sort by reversed binary key
Time: O(n log n · b)  Space: O(n)
Sort by the integer formed by reversing each value's binary digits,
breaking ties by the original value. n ≤ 100, values ≤ 1e9, so b ≤ 30.

EN:
The binary reflection drops leading zeros of the reversed bit string,
which is exactly what interpreting that reversed string as a binary
integer does. Build the key with `bin(x)[2:][::-1]` and convert it back
with base 2. Sort by the pair (reflection, original value) so equal
reflections keep the smaller original number first.

UZ:
Ikkilik aks ettirish teskari bit satrining boshidagi nollarni tashlab
yuboradi; bu satrni ikkilik butun son sifatida o'qishning o'zi shunday
qiladi. Kalitni `bin(x)[2:][::-1]` bilan yasab, 2-asosda qayta
o'qiymiz. (aks, asl qiymat) juftligi bo'yicha tartiblaymiz, shunda bir
xil aksda kichikroq asl son oldin turadi.
"""


class Solution:
    def sortByReflection(self, nums: list[int]) -> list[int]:
        def reflection(x: int) -> int:
            return int(bin(x)[2:][::-1], 2)

        return sorted(nums, key=lambda x: (reflection(x), x))
