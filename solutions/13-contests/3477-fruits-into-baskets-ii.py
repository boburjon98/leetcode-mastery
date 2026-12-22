"""
3477. Fruits Into Baskets II
https://leetcode.com/problems/fruits-into-baskets-ii/

Pattern: Leftmost fitting basket
Time: O(n^2)  Space: O(n)
Place each fruit in order into the leftmost unused basket
whose capacity is at least that fruit. Return how many
fruits stay unplaced. n ≤ 100.

EN:
Walk the fruits from left to right. For each fruit, scan
the baskets from the left and take the first basket that
is still free and large enough. Mark that basket used.
If the scan finishes with no fit, the fruit stays
unplaced and the answer grows by one. Earlier fruits keep
the baskets they already took, so a later fruit only sees
the baskets that remain.

UZ:
Mevalarni chapdan o'ngga yuramiz. Har bir meva uchun
savatlarni chapdan ko'rib chiqamiz va hali bo'sh hamda
sig'imi yetarli bo'lgan birinchi savatni olamiz. Shu
savatni band deb belgilaymiz. Mos savat topilmasa, meva
joylanmagan qoladi va javob bittaga oshadi. Oldingi
mevalar olgan savatlar saqlanadi, shuning uchun keyingi
meva faqat qolgan savatlarni ko'radi.
"""

from typing import List


class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        n = len(fruits)
        used = [False] * n
        unplaced = 0
        for f in fruits:
            placed = False
            for j in range(n):
                if not used[j] and baskets[j] >= f:
                    used[j] = True
                    placed = True
                    break
            if not placed:
                unplaced += 1
        return unplaced
