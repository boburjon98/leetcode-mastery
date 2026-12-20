"""
4065. Rearrange Array by Removing Distinct Values
https://leetcode.com/problems/rearrange-array-by-removing-distinct-values/

Pattern: Count values and peel one copy of each remaining value
Time: O(n * m)  Space: O(m)
Each operation appends every value still present, in ascending order,
and removes one occurrence of each. n, values ≤ 100.

EN:
Count how many times each value occurs. While any count remains,
collect the values that still have a positive count, sort them, and
append that sorted group. Then decrease each of those counts by one
and drop a value when its count reaches zero. Each pass is one
operation, and the appended group is already in the required order.

UZ:
Har bir qiymat necha marta uchrashini sanaymiz. Biror sanoq qolgan
ekan, hali musbat sanoqli qiymatlarni yig'amiz, saralaymiz va shu
saralangan guruhni qo'shamiz. Keyin shu qiymatlarning har bir
sanog'ini bittaga kamaytiramiz va sanoq nolga yetganda qiymatni
olib tashlaymiz. Har bir o'tish bitta amal, qo'shilgan guruh esa
allaqachon kerakli tartibda.
"""

from collections import Counter


class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        freq = Counter(nums)
        ans = []
        while freq:
            vals = sorted(freq)
            ans.extend(vals)
            for v in vals:
                freq[v] -= 1
                if freq[v] == 0:
                    del freq[v]
        return ans
