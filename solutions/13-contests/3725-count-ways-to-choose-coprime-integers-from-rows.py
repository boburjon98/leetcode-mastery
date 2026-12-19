"""
3725. Count Ways to Choose Coprime Integers from Rows
https://leetcode.com/problems/count-ways-to-choose-coprime-integers-from-rows/

Pattern: DP over the running GCD
Time: O(m · n · D)  Space: O(D)
Choose one value from each row so the GCD of the choices is 1.
m, n, values ≤ 150, so the number of reachable GCDs stays small.
Answer modulo 1e9+7.

EN:
Process the rows from top to bottom. dp[g] is the number of ways to
choose one value from every row seen so far with GCD exactly g. The
start state is dp[0] = 1, because the GCD of a value with 0 is that
value. For each row, every stored GCD is combined with every value in
the row, and the new GCD receives those ways. After the last row, the
answer is the number of ways whose GCD is 1, or 0 when that state
never appears.

UZ:
Qatorlarni yuqoridan pastga ko'rib chiqamiz. dp[g] — shu paytgacha
har qatordan bitta qiymat tanlab, GCD aynan g bo'lgan usullar soni.
Boshlang'ich holat dp[0] = 1, chunki qiymatning 0 bilan GCD si o'sha
qiymat. Har qatorda saqlangan har GCD qatordagi har qiymat bilan
birlashtiriladi va yangi GCD shu usullarni oladi. Oxirgi qatordan
keyin javob GCD 1 bo'lgan usullar soni, bunday holat bo'lmasa 0.
"""

import math


class Solution:
    def countCoprime(self, mat: list[list[int]]) -> int:
        mod = 10**9 + 7
        dp = {0: 1}
        for row in mat:
            nxt = {}
            for g, ways in dp.items():
                for x in row:
                    ng = math.gcd(g, x)
                    nxt[ng] = (nxt.get(ng, 0) + ways) % mod
            dp = nxt
        return dp.get(1, 0)
