"""
3834. Merge Adjacent Equal Elements
https://leetcode.com/problems/merge-adjacent-equal-elements/

Pattern: Stack that folds a run of equal adjacent values
Time: O(n)  Space: O(n)
Repeatedly replace the leftmost equal adjacent pair by their sum
until no equal neighbors remain. Return the final array. n ≤ 1e5.

EN:
Scan the array from left to right and keep a stack of values that
cannot merge further with what is already kept. When the next value
equals the stack top, pop the top and add it into the current value.
That sum may equal the new top, so the check repeats. The merged
value is then pushed. The stack is the array after every possible
merge.

UZ:
Massivni chapdan o'ngga ko'rib, allaqachon saqlangan qiymatlar
bilan boshqa birlasha olmaydigan qiymatlar stekini yuritamiz.
Keyingi qiymat stek tepasiga teng bo'lsa, tepani olib joriy
qiymatga qo'shamiz. Bu yig'indi yangi tepaga teng bo'lishi mumkin,
shuning uchun tekshiruv takrorlanadi. Keyin birlashgan qiymat
stekka qo'yiladi. Stek barcha mumkin bo'lgan birlashishlardan
keyingi massivdir.
"""

from typing import List


class Solution:
    def mergeAdjacent(self, nums: List[int]) -> List[int]:
        stack = []
        for x in nums:
            while stack and stack[-1] == x:
                x += stack.pop()
            stack.append(x)
        return stack
