"""
4117. Minimum Range After Sum Operations
https://leetcode.com/problems/minimum-range-after-sum-operations/

Pattern: Math / classification
Time: O(1)  Space: O(1)

EN:
Sort a,b,c as x <= y <= z. Doing nothing leaves range z-x.
Any replacement writes a sum of two positives, so the new value is the new max
and the range becomes either z (replace x or y) or y (replace z).
Further ops never beat y, because the middle value never drops below y.
Answer: min(z - x, y).

UZ:
a,b,c ni tartiblab x <= y <= z deb olaylik. Operatsiyasiz range = z-x.
Har qanday almashtirish ikki musbatning yig'indisini yozadi — yangi qiymat
maksimum bo'ladi; range z (x yoki y ni almashtirsak) yoki y (z ni almashtirsak).
Keyingi operatsiyalar y dan yaxshiroq chiqmaydi: o'rta qiymat y dan pastga
tushmaydi. Javob: min(z - x, y).
"""


class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        x, y, z = sorted((a, b, c))
        return min(z - x, y)
