"""
3951. Minimum Energy to Maintain Brightness
https://leetcode.com/problems/minimum-energy-to-maintain-brightness/

Pattern: Interval merge + ceil brightness / 3
Time: O(m log m)  Space: O(1) extra
One bulb lights itself and neighbors, so ceil(brightness/3) bulbs cover
the requirement. Energy is that count times merged active time.

EN:
A lit bulb illuminates at most three positions, and ceil(brightness/3)
bulbs can always reach the required brightness when brightness ≤ n.
The configuration can stay fixed for the whole active period, so the
answer is bulbs times the number of distinct integer times covered by
any interval. Sort intervals and merge when the next start is at most
one past the current end, including touching ranges. Add each merged
length, then multiply by bulbs.

UZ:
Yoqilgan lampochka ko'pi bilan uchta joyni yoritadi va brightness ≤ n
bo'lganda ceil(brightness/3) lampochka yetadi. Konfiguratsiya butun
faol vaqt davomida o'zgarmasligi mumkin, shuning uchun javob lampochka
soni va intervallar qoplagan turli butun vaqtlar ko'paytmasi. Intervallarni
saralab, keyingi start joriy end + 1 dan oshmasa birlashtiramiz.
Har birlashgan uzunlikni qo'shib, lampochka soniga ko'paytiramiz.
"""

from typing import List


class Solution:
    def minEnergy(
        self, n: int, brightness: int, intervals: List[List[int]]
    ) -> int:
        bulbs = (brightness + 2) // 3
        intervals.sort()
        active = 0
        cs, ce = intervals[0]
        for s, e in intervals[1:]:
            if s <= ce + 1:
                if e > ce:
                    ce = e
            else:
                active += ce - cs + 1
                cs, ce = s, e
        active += ce - cs + 1
        return bulbs * active
