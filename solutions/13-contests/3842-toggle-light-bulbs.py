"""
3842. Toggle Light Bulbs
https://leetcode.com/problems/toggle-light-bulbs/

Pattern: Boolean toggle by bulb index
Time: O(n + 100)  Space: O(1)
Flip each mentioned bulb and return the bulbs that finish on, sorted.
Bulb ids are from 1 to 100.

EN:
All 100 bulbs start off. Each value in the input flips that bulb:
off becomes on, and on becomes off. After every flip, collect the
indices that are on. Walking those indices from 1 to 100 returns them
already sorted.

UZ:
Barcha 100 lampochka o'chiq boshlanadi. Kirishdagi har qiymat shu
lampochkani ag'daradi: o'chiq yoniq bo'ladi, yoniq o'chiq bo'ladi.
Har ag'darishdan keyin yoniq indekslarni yig'amiz. Ularni 1 dan 100
gacha yurish allaqachon tartiblangan holda qaytaradi.
"""


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = [False] * 101
        for b in bulbs:
            on[b] = not on[b]
        return [i for i in range(1, 101) if on[i]]
