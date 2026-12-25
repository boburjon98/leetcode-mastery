"""
3699. Number of ZigZag Arrays I
https://leetcode.com/problems/number-of-zigzag-arrays-i/

Pattern: Prefix-sum DP on last value and last direction
Time: O(n · (r - l + 1))  Space: O(r - l + 1)
Count arrays of length n with values in [l, r], no equal neighbors,
and no three consecutive strictly increasing or decreasing values.
n ≤ 2000 and r ≤ 2000, so each step can rebuild prefix sums.

EN:
Map the allowed values to 0..m-1. After two positions, up[v] counts
arrays that end at v after a rise, and down[v] counts arrays that end
at v after a fall. A new rise to x can only follow a fall, and only
from a smaller previous value, so the new up count is the prefix sum
of down below x. A new fall to x can only follow a rise from a larger
previous value, so the new down count is the suffix sum of up above x.
After n positions, add every up and down count and take the result
modulo 1e9+7.

UZ:
Ruxsat etilgan qiymatlarni 0..m-1 ga o'tkazamiz. Ikki pozitsiyadan
keyin up[v] v da ko'tarilish bilan tugagan massivlarni, down[v] esa
v da tushish bilan tugagan massivlarni sanaydi. x ga yangi ko'tarilish
faqat tushishdan keyin va oldingi qiymat kichikroq bo'lganda mumkin,
shuning uchun yangi up soni x dan past down prefiks yig'indisi.
x ga yangi tushish faqat ko'tarilishdan keyin va oldingi qiymat
kattaroq bo'lganda mumkin, shuning uchun yangi down soni x dan yuqori
up suffiks yig'indisi. n pozitsiyadan keyin barcha up va down sonlarini
qo'shib, natijani 1e9+7 bo'yicha olamiz.
"""


class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        MOD = 10**9 + 7
        m = r - l + 1
        # length 2
        up = [0] * m
        down = [0] * m
        for v in range(m):
            up[v] = v  # previous values 0..v-1
            down[v] = m - 1 - v
        for _ in range(3, n + 1):
            pref_down = [0] * (m + 1)
            pref_up = [0] * (m + 1)
            for i in range(m):
                pref_down[i + 1] = (pref_down[i] + down[i]) % MOD
                pref_up[i + 1] = (pref_up[i] + up[i]) % MOD
            nup = [0] * m
            ndown = [0] * m
            for x in range(m):
                # last step up: previous < x and previous ended with down
                nup[x] = pref_down[x]
                # last step down: previous > x and previous ended with up
                ndown[x] = (pref_up[m] - pref_up[x + 1]) % MOD
            up, down = nup, ndown
        return (sum(up) + sum(down)) % MOD
