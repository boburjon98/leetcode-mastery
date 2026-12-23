"""
3751. Total Waviness of Numbers in Range I
https://leetcode.com/problems/total-waviness-of-numbers-in-range-i/

Pattern: Scan each number and count interior peaks and valleys
Time: O((num2 - num1 + 1) * d)  Space: O(d)
Waviness counts interior digits that are strict peaks or strict
valleys. Sum that count over [num1, num2]. num2 ≤ 1e5.

EN:
A number with fewer than three digits has waviness 0. Otherwise
walk every interior digit and add one when it is strictly larger
than both neighbors or strictly smaller than both. Sum those
counts for every integer from num1 through num2.

UZ:
Uchta raqamdan kam sonning to'lqinliligi 0. Aks holda har bir
ichki raqamni ko'rib, u ikkala qo'shnisidan qat'iy katta yoki
qat'iy kichik bo'lsa, bir qo'shamiz. Shu hisoblarni num1 dan
num2 gacha har bir butun son uchun yig'amiz.
"""


class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        def wav(x: int) -> int:
            s = str(x)
            if len(s) < 3:
                return 0
            c = 0
            for i in range(1, len(s) - 1):
                left = s[i - 1]
                mid = s[i]
                right = s[i + 1]
                if mid > left and mid > right:
                    c += 1
                elif mid < left and mid < right:
                    c += 1
            return c

        return sum(wav(x) for x in range(num1, num2 + 1))
