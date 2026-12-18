"""
4008. Minimum Initial Strength to Defeat All Monsters
https://leetcode.com/problems/minimum-initial-strength-to-defeat-all-monsters/

Pattern: Difference-array boosts and binary search
Time: O((n + b) log S)  Space: O(n)
Find the smallest starting strength that defeats every monster in order.
n, boosts ≤ 5e4, strengths ≤ 1e9, so S = sum(monsters) fits binary search.

EN:
Boosts only help the defeat check. Build the bonus at each index with a
difference array: add v at the left end of a boost and subtract v just
after the right end, then take prefix sums. A candidate start is feasible
when, for every monster, current strength plus that bonus is at least the
monster strength. After a win, strength drops by the monster strength and
is clamped at 0. The bonus never changes the stored strength.

Feasibility is monotone: a larger start never leaves a later fight with
less strength than a smaller start. Binary search the start from 0
through the sum of all monster strengths. That sum always works, because
without any bonus the remaining strength before each monster is exactly
the sum of the monsters still ahead.

UZ:
Boostlar faqat yengish tekshiruviga yordam beradi. Har indeksdagi
bonusni farq massivi bilan quramiz: boost chap uchiga v qo'shamiz va
o'ng uchidan keyin v ni ayiramiz, keyin prefiks yig'indisini olamiz.
Nomzod start har monster uchun joriy kuch plus shu bonus monster
kuchidan kam bo'lmasa yaroqli. G'alabadan keyin kuch monster kuchiga
kamayadi va 0 da to'xtaydi. Bonus saqlangan kuchni o'zgartirmaydi.

Yaroqlilik monoton: kattaroq start keyingi jangda kichikroq startdan
kam kuch qoldirmaydi. Startni 0 dan barcha monster kuchlari
yig'indisigacha ikkilik qidiramiz. Bu yig'indi doim yetadi, chunki
bonussiz har monster oldidagi qolgan kuch oldinda turgan monsterlar
yig'indisiga teng.
"""


class Solution:
    def minInitialStrength(self, monsters: list[int], boosts: list[list[int]]) -> int:
        n = len(monsters)
        diff = [0] * (n + 1)
        for l, r, v in boosts:
            diff[l] += v
            diff[r + 1] -= v
        bonus = [0] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            bonus[i] = cur

        def ok(start: int) -> bool:
            strength = start
            for i, need in enumerate(monsters):
                if strength + bonus[i] < need:
                    return False
                strength -= need
                if strength < 0:
                    strength = 0
            return True

        lo, hi = 0, sum(monsters)
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
