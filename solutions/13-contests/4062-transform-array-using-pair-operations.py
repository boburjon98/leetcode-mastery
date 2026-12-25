"""
4062. Transform Array Using Pair Operations
https://leetcode.com/problems/transform-array-using-pair-operations/

Pattern: Pair updates preserve the array sum
Time: O(n)  Space: O(1)
One operation chooses two indices and an integer delta. It writes
delta into one position and puts the leftover sum into the other.
n ≤ 1e5, values fit in 64-bit sums.

EN:
The two chosen positions keep the same sum after the operation, so
the whole array sum never changes. Different sums cannot become
equal. Equal sums are also enough: rewrite the first n-1 entries to
the target values, always pairing with the last index. The preserved
total then forces the last entry to match the target as well.

UZ:
Tanlangan ikki pozitsiya amaldan keyin bir xil yig'indini saqlaydi,
shuning uchun butun massiv yig'indisi o'zgarmaydi. Turli yig'indilar
teng bo'la olmaydi. Teng yig'indilar ham yetarli: birinchi n-1
elementni maqsad qiymatlariga yozamiz va doim oxirgi indeks bilan
juftlaymiz. Saqlangan yig'indi keyin oxirgi elementni ham maqsadga
moslashga majbur qiladi.
"""


class Solution:
    def canTransform(self, source: list[int], target: list[int]) -> bool:
        return sum(source) == sum(target)
