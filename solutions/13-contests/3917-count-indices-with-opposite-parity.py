"""
3917. Count Indices With Opposite Parity
https://leetcode.com/problems/count-indices-with-opposite-parity/

Pattern: Suffix counts of odd and even values
Time: O(n)  Space: O(n)
For each index, count later indices whose value has the
opposite parity. n ≤ 100.

EN:
Walk the array from right to left and keep how many later
values are odd and how many are even. When the current
value is odd, its score is the number of later even
values. When it is even, its score is the number of later
odd values. After recording the score, add the current
value to the matching suffix count so the next index to
the left can use it.

UZ:
Massivni o'ngdan chapga yuramiz va keyingi qiymatlardan
nechtasi toq va nechtasi juft ekanini saqlaymiz. Joriy
qiymat toq bo'lsa, uning balli keyingi juft qiymatlar
soni. Juft bo'lsa, balli keyingi toq qiymatlar soni.
Ballni yozgach, joriy qiymatni mos suffiks sanog'iga
qo'shamiz, shunda chapdagi keyingi indeks undan
foydalana oladi.
"""

from typing import List


class Solution:
    def countOppositeParity(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * n
        odd = even = 0
        for i in range(n - 1, -1, -1):
            if nums[i] % 2:
                ans[i] = even
                odd += 1
            else:
                ans[i] = odd
                even += 1
        return ans
