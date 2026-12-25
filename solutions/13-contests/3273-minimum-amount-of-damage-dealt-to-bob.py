"""
3273. Minimum Amount of Damage Dealt to Bob
https://leetcode.com/problems/minimum-amount-of-damage-dealt-to-bob/

Pattern: Kill enemies in decreasing damage over kill time
Time: O(n log n)  Space: O(n)
Each living enemy deals its damage every second, and Bob
removes one enemy after power hits. Minimize the damage
taken before every enemy dies. n ≤ 1e5.

EN:
An enemy with health h needs ceil(h / power) seconds to die,
and it keeps dealing damage during those seconds and during
every second spent on enemies killed before it. Two enemies
are best ordered by comparing damage times the other one's
kill time: the one with the larger damage-to-time ratio dies
first. Sorting by that ratio and then charging the damage
that is still alive for each kill gives the minimum total.

UZ:
h sog'liqqa ega dushman ceil(h / power) soniyada o'ladi va
shu soniyalar hamda undan oldin o'ldirilgan dushmanlarga
ketgan har bir soniya davomida zarar yetkazadi. Ikki
dushmanni solishtirishda zararni ikkinchisining o'lish
vaqtiga ko'paytiramiz: zararning vaqtga nisbati kattaroq
bo'lgani oldin o'ladi. Shu nisbat bo'yicha saralab, har bir
o'ldirishda hali tirik zarar yig'indisini hisoblasak,
eng kichik jami zarar chiqadi.
"""


from typing import List


class Solution:
    def minDamage(self, power: int, damage: List[int], health: List[int]) -> int:
        enemies = []
        for d, h in zip(damage, health):
            t = (h + power - 1) // power
            enemies.append((d, t))
        enemies.sort(key=lambda x: x[0] / x[1], reverse=True)
        total = sum(damage)
        ans = 0
        for d, t in enemies:
            ans += total * t
            total -= d
        return ans
