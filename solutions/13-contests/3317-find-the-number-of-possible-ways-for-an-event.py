"""
3317. Find the Number of Possible Ways for an Event
https://leetcode.com/problems/find-the-number-of-possible-ways-for-an-event/

Pattern: Stirling partitions, then choose stages and band scores
Time: O(n x + x)  Space: O(n x)
Assign n performers to x stages. Each used stage is a band and
gets a score from 1 to y. n, x, y ≤ 1000. Answer modulo 1e9+7.

EN:
Performers are distinct and stages are distinct, so an
assignment is a function from performers to stages. Group the
assignments by the number k of stages that receive at least one
performer. The Stirling number of the second kind counts the
ways to split the performers into k unlabeled non-empty bands.
Multiply by the ways to choose those k stages and by k!, which
labels the bands with the chosen stages. Each of the k bands
then receives one of y scores, so multiply by y^k. Sum over
every feasible k.

UZ:
Ijrochilar va sahnalar farqlanadi, shuning uchun tayinlash
ijrochilardan sahnalarga funksiya. Tayinlashlarni kamida bitta
ijrochi olgan sahnalar soni k bo'yicha guruhlaymiz. Ikkinchi
tur Stirling soni ijrochilarni k ta nomsiz bo'sh bo'lmagan
guruhga bo'lish yo'llarini sanaydi. Shu k sahnani tanlash
yo'llariga va guruhlarni tanlangan sahnalar bilan belgilaydigan
k! ga ko'paytiramiz. Keyin k guruhning har biri y tadan ball
oladi, shuning uchun y^k ga ko'paytiramiz. Mumkin bo'lgan har
bir k bo'yicha yig'amiz.
"""


class Solution:
    def numberOfWays(self, n: int, x: int, y: int) -> int:
        MOD = 10**9 + 7
        # stir[i][k] = ways to partition i performers into k non-empty unlabeled groups
        stir = [[0] * (x + 1) for _ in range(n + 1)]
        stir[0][0] = 1
        for i in range(1, n + 1):
            for k in range(1, min(i, x) + 1):
                stir[i][k] = (k * stir[i - 1][k] + stir[i - 1][k - 1]) % MOD

        fact = [1] * (x + 1)
        for i in range(1, x + 1):
            fact[i] = fact[i - 1] * i % MOD
        inv_fact = [1] * (x + 1)
        inv_fact[x] = pow(fact[x], MOD - 2, MOD)
        for i in range(x, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD

        def comb(a, b):
            if b < 0 or b > a:
                return 0
            return fact[a] * inv_fact[b] % MOD * inv_fact[a - b] % MOD

        ans = 0
        limit = min(n, x)
        for k in range(1, limit + 1):
            ways = stir[n][k] * fact[k] % MOD
            ways = ways * comb(x, k) % MOD
            ways = ways * pow(y, k, MOD) % MOD
            ans = (ans + ways) % MOD
        return ans
