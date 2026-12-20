"""
4049. Count Values With Equally Spaced Occurrences II
https://leetcode.com/problems/count-values-with-equally-spaced-occurrences-ii/

Pattern: Group indices, then test a constant occurrence gap
Time: O(n)  Space: O(n)
A value is special when it appears at least three times and every
gap between consecutive occurrences is the same. n ≤ 1e5.

EN:
Collect the indices of every value. Skip a value that appears fewer
than three times. Otherwise take the gap between its first two
indices and check that every later consecutive gap equals that same
gap. Count the values whose occurrences all share one gap.

UZ:
Har bir qiymatning indekslarini yig'amiz. Uch martadan kam
uchraydigan qiymatni o'tkazib yuboramiz. Aks holda birinchi ikki
indeks orasidagi farqni olamiz va keyingi har bir ketma-ket farq
shu farqqa tengligini tekshiramiz. Barcha uchrashlari bitta
oraliqqa ega bo'lgan qiymatlarni sanaymiz.
"""


class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        pos = {}
        for i, x in enumerate(nums):
            pos.setdefault(x, []).append(i)
        ans = 0
        for idxs in pos.values():
            if len(idxs) < 3:
                continue
            gap = idxs[1] - idxs[0]
            if all(idxs[i] - idxs[i - 1] == gap for i in range(2, len(idxs))):
                ans += 1
        return ans
