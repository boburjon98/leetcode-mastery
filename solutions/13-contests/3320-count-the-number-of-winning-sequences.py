"""
3320. Count The Number of Winning Sequences
https://leetcode.com/problems/count-the-number-of-winning-sequences/

Pattern: DP over Bob's last creature and the score difference
Time: O(n^2)  Space: O(n)
Count Bob sequences that beat Alice. Bob never repeats a
creature in consecutive rounds. n ≤ 1000. Answer modulo 1e9+7.

EN:
Fire beats Earth, Water beats Fire, and Earth beats Water. A
round gives Bob +1, Alice +1, or neither. Track Bob's score
minus Alice's score. After each round that difference changes
by -1, 0, or +1, so it stays between -n and n. The state is the
round, Bob's last creature, and that difference. From a state,
Bob may play either of the other two creatures. Add the ways
into the next difference. At the end, sum the states whose
difference is positive.

UZ:
Olov Yerni, Suv Olovni, Yer Suvni yengadi. Raund Bobga +1,
Alicega +1 yoki hech kimga ochko bermaydi. Bob ochkosidan
Alice ochkosini ayirib boramiz. Har raunddan keyin bu farq
-1, 0 yoki +1 ga o'zgaradi, shuning uchun -n va n orasida
qoladi. Holat raund, Bobning oxirgi mavjudoti va shu farq.
Holatdan Bob qolgan ikki mavjudotdan birini o'ynay oladi.
Yo'llarni keyingi farqqa qo'shamiz. Oxirida farqi musbat
holatlarni yig'amiz.
"""


class Solution:
    def countWinningSequences(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)
        creatures = 'FWE'
        # score delta for Bob minus Alice when Bob plays b and Alice plays a
        def delta(a, b):
            if a == b:
                return 0
            beat = {('F', 'E'), ('W', 'F'), ('E', 'W')}
            return 1 if (b, a) in beat else -1

        offset = n
        dp = [[0] * (2 * n + 1) for _ in range(3)]
        for b in range(3):
            d = delta(s[0], creatures[b])
            dp[b][d + offset] = 1
        for i in range(1, n):
            ndp = [[0] * (2 * n + 1) for _ in range(3)]
            for prev in range(3):
                row = dp[prev]
                for diff in range(-i, i + 1):
                    ways = row[diff + offset]
                    if not ways:
                        continue
                    for b in range(3):
                        if b == prev:
                            continue
                        nd = diff + delta(s[i], creatures[b])
                        ndp[b][nd + offset] = (ndp[b][nd + offset] + ways) % MOD
            dp = ndp
        ans = 0
        for b in range(3):
            for diff in range(1, n + 1):
                ans = (ans + dp[b][diff + offset]) % MOD
        return ans
