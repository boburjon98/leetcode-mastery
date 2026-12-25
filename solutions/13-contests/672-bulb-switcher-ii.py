"""
672. Bulb Switcher II
https://leetcode.com/problems/bulb-switcher-ii/

Pattern: Case analysis on bulb count and press count
Time: O(1)  Space: O(1)
n bulbs start on. Four buttons flip all, even, odd, or
labels 3k+1. Make exactly presses presses and count the
distinct on/off configurations. 1 ≤ n ≤ 1000, 0 ≤ presses ≤ 1000.

EN:
Pressing a button twice cancels, and button order does not
matter, so the reachable states depend on how many bulbs
there are and whether one or two presses are available.
With no presses the starting all-on state is the only one.
One bulb can only end on or off once a press is allowed.
Two bulbs reach three states after one press and all four
states once two presses are allowed. From three bulbs on,
one press reaches four states, two presses reach seven, and
three or more presses reach all eight states that the first
three bulbs can form. Later bulbs repeat that same pattern.

UZ:
Tugmani ikki marta bosish bekor qiladi va tugmalar tartibi
ahamiyatsiz, shuning uchun yetib boriladigan holatlar chiroq
soniga va bir yoki ikki bosish bor-yo'qligiga bog'liq.
Bosish bo'lmasa, boshlang'ich hammasi yoniq holat yagona.
Bitta chiroq bosish ruxsat etilgach faqat yoniq yoki o'chiq
bo'la oladi. Ikki chiroq bir bosishdan keyin uch holatga,
ikki bosish ruxsat etilgach esa to'rt holatning hammasiga
yetadi. Uchta chiroqdan boshlab bir bosish to'rt holatga,
ikki bosish yetti holatga, uch va undan ortiq bosish esa
birinchi uch chiroq hosil qila oladigan sakkiz holatning
hammasiga yetadi. Keyingi chiroqlar shu naqshni takrorlaydi.
"""


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8
