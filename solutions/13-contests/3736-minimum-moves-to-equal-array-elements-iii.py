"""
3736. Minimum Moves to Equal Array Elements III
https://leetcode.com/problems/minimum-moves-to-equal-array-elements-iii/

Pattern: Raise every element up to the current maximum
Time: O(n)  Space: O(1)
One move increases a single element by 1. Return the fewest
moves that make every element equal. n ≤ 100, nums[i] ≤ 100.

EN:
Moves can only increase values, so the common final value
cannot be smaller than the largest element already present.
Choosing any larger target only adds extra moves. The minimum
is therefore the number of increments needed to raise every
element to that maximum.

UZ:
Yurishlar qiymatlarni faqat oshiradi, shuning uchun umumiy
yakuniy qiymat allaqachon mavjud eng katta elementdan kichik
bo'la olmaydi. Undan kattaroq nishon tanlash faqat qo'shimcha
yurish qo'shadi. Shuning uchun minimum har bir elementni shu
maksimumgacha ko'tarish uchun kerakli oshirishlar sonidir.
"""


class Solution:
    def minMoves(self, nums: list[int]) -> int:
        mx = max(nums)
        return sum(mx - x for x in nums)
