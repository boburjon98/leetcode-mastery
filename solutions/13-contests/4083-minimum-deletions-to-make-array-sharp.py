"""
4083. Minimum Deletions to Make Array Sharp
https://leetcode.com/problems/minimum-deletions-to-make-array-sharp/

Pattern: Count adjacent equal pairs
Time: O(n)  Space: O(1)
Sharp means every adjacent pair has XOR != 0, which is the same as
adjacent values being unequal. n ≤ 100.

EN:
Two integers have XOR 0 if and only if they are equal, so the array is
sharp exactly when no two remaining neighbors are equal. Relative order
is fixed, so each contiguous run of equal values may keep only one
element. A run of length k costs k - 1 deletions and contains exactly
k - 1 adjacent equal pairs. Neighbors of different runs already differ,
and deleting extras inside a run never creates a new equal adjacency.
One scan that counts nums[i] == nums[i - 1] is therefore the minimum.

UZ:
Ikki butun sonning XOR i faqat ular teng bo'lganda 0, shuning uchun
massiv qo'shni qolgan qiymatlar teng bo'lmaganda sharp bo'ladi. Tartib
saqlanadi, shuning uchun har teng blokdan faqat bitta element qoladi.
Uzunligi k blok k - 1 o'chirish talab qiladi va aynan k - 1 ta qo'shni
teng juftlikka ega. Turli bloklar chegarasidagi qo'shnilar allaqachon
farq qiladi, blok ichidagi ortiqchalarni o'chirish yangi teng juftlik
yaratmaydi. nums[i] == nums[i - 1] sonini sanash yetarli.
"""

from typing import List


class Solution:
    def minDeletions(self, nums: List[int]) -> int:
        deletions = 0
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                deletions += 1
        return deletions
