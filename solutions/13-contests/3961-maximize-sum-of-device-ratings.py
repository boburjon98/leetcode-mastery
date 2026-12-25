"""
3961. Maximize Sum of Device Ratings
https://leetcode.com/problems/maximize-sum-of-device-ratings/

Pattern: Greedy over per-device minima
Time: O(m · n log n)  Space: O(m)
Raise device ratings by moving at most one unit out of each device.
m · n ≤ 2e5.

EN:
With no moves, the sum is the sum of device minima. A device can raise
its rating from its minimum to its second minimum only when it has at
least two units and those two values differ: it gives away one copy of
the minimum. Let glob be the smallest unit in the whole input. One
candidate keeps that global minimum on a device that already holds it,
sets that device's rating to glob, and lets every other device use its
raised rating when it can. When there are at least two devices, another
candidate moves the global minimum from a device that can give it away
onto the device whose raised rating is currently smallest, so the
receiver's rating becomes glob and the giver keeps its second minimum.
The answer is the best of the baseline and these candidates.

UZ:
Ko'chirishsiz yig'indi qurilma minimumlari yig'indisi. Qurilma
reytingini minimumdan ikkinchi minimumga faqat kamida ikkita birlik
bo'lsa va bu ikki qiymat farq qilsa ko'tara oladi: u minimumning
bitta nusxasini beradi. glob — butun kirishdagi eng kichik birlik.
Bitta nomzod shu global minimumni uni allaqachon ushlab turgan
qurilmada qoldiradi, shu qurilma reytingini glob qiladi va boshqa
har qurilmaga, imkon bo'lsa, ko'tarilgan reytingini beradi. Kamida
ikkita qurilma bo'lsa, boshqa nomzod global minimumni uni bera
oladigan qurilmadan hozircha ko'tarilgan reytingi eng kichik
qurilmaga o'tkazadi: qabul qiluvchi reytingi glob bo'ladi, beruvchi
esa ikkinchi minimumini saqlaydi. Javob boshlang'ich yig'indi va shu
nomzodlarning eng yaxshisi.
"""


class Solution:
    def maxRatings(self, units: list[list[int]]) -> int:
        m = len(units)
        info = []
        for u in units:
            su = sorted(u)
            first = su[0]
            second = su[1] if len(su) > 1 else first
            can = len(su) > 1 and second > first
            info.append((first, second, can))

        base = sum(x[0] for x in info)
        glob = min(x[0] for x in info)
        best = base
        contrib = [(sec if can else mn) for mn, sec, can in info]
        sum_contrib = sum(contrib)

        for s in range(m):
            if info[s][0] == glob:
                tot = sum_contrib - contrib[s] + glob
                if tot > best:
                    best = tot

        if m >= 2:
            # two receivers with the smallest contribution
            order = sorted(range(m), key=lambda i: contrib[i])
            for g in range(m):
                mn, sec, can = info[g]
                if mn != glob or not can:
                    continue
                r = order[0] if order[0] != g else order[1]
                tot = sum_contrib - contrib[g] - contrib[r] + sec + glob
                if tot > best:
                    best = tot
        return best
