"""
3675. Minimum Operations to Transform String
https://leetcode.com/problems/minimum-operations-to-transform-string/

Pattern: Take the farthest forward distance from any letter to a
Time: O(n)  Space: O(1)
One operation advances every copy of one letter to the next
letter, and z wraps to a. Turn the whole string into a.
n ≤ 5e5.

EN:
A letter can move only forward around the alphabet. The letter
farthest from a needs that many advances, so the answer cannot
be smaller. It is also enough: always advance a letter that
still has the most remaining steps. Letters that meet become
the same letter and then move together, and no letter is ever
left behind the original farthest one. The distance of a letter
is 26 minus its offset from a, and a itself contributes 0.

UZ:
Harf alifbo bo'ylab faqat oldinga yura oladi. a dan eng uzoq
harf shuncha marta siljishi kerak, shuning uchun javob bundan
kichik bo'la olmaydi. Bu yetarli ham: doim hali eng ko'p
qadam qolgan harfni siljitamiz. Uchrashgan harflar bir xil
harfga aylanadi va keyin birga yuradi, hech bir harf
boshlang'ich eng uzoq harfdan orqada qolmaydi. Harf masofasi
a dan siljishini 26 dan ayirish, a ning o'zi esa 0.
"""


class Solution:
    def minOperations(self, s: str) -> int:
        best = 0
        for ch in s:
            best = max(best, (26 - (ord(ch) - 97)) % 26)
        return best
