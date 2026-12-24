"""
319. Bulb Switcher
https://leetcode.com/problems/bulb-switcher/

Pattern: Count perfect squares with an integer square root
Time: O(1)  Space: O(1)
n bulbs start off. Round i toggles every i-th bulb. Return how
many bulbs are on after n rounds. 0 ≤ n ≤ 1e9.

EN:
Bulb k is toggled once for each of its divisors. Divisors come
in pairs, so most bulbs are toggled an even number of times and
finish off. A perfect square has one divisor paired with itself,
so it is toggled an odd number of times and finishes on. The
bulbs left on are therefore the perfect squares from 1 through
n, and their count is the integer square root of n.

UZ:
k-chiroq o'zining har bir bo'luvchisi uchun bir marta
almashtiriladi. Bo'luvchilar juft bo'lib keladi, shuning uchun
ko'p chiroqlar juft marta almashadi va o'chiq qoladi. To'liq
kvadratning bitta bo'luvchisi o'zi bilan juftlashadi, shuning
uchun u toq marta almashadi va yoniq qoladi. Yoniq qoladigan
chiroqlar 1 dan n gacha bo'lgan to'liq kvadratlar, ularning soni
esa n ning butun kvadrat ildizidir.
"""

import math


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)
