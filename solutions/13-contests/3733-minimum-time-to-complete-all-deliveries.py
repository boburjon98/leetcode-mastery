"""
3733. Minimum Time to Complete All Deliveries
https://leetcode.com/problems/minimum-time-to-complete-all-deliveries/

Pattern: Binary search on time with recharge slot counts
Time: O(log(d1 + d2))  Space: O(1)
Two drones need d1 and d2 deliveries. Only one drone flies
in an hour, and drone i cannot fly on multiples of r_i.
Return the earliest hour when both quotas can be finished.
d_i ≤ 1e9, r_i ≤ 3e4.

EN:
A candidate time t is feasible when three counts hold.
Drone 1 has t - floor(t / r1) free hours, drone 2 has
t - floor(t / r2) free hours, and the hours when at least
one drone can fly are t - floor(t / lcm(r1, r2)). Each
drone must have enough free hours for its own quota, and
the shared calendar must have enough hours for both quotas
together. Those three checks are sufficient, because hours
that only one drone can use are assigned to that drone
first and the hours both can use fill whatever remains.
Feasibility is monotone in t, so binary search finds the
smallest feasible hour.

UZ:
Nomzod vaqt t uchta sanoq bajarilganda yaroqli. Birinchi
dronning t - floor(t / r1) bo'sh soati, ikkinchisining
t - floor(t / r2) bo'sh soati bor, kamida bitta dron ucha
oladigan soatlar esa t - floor(t / lcm(r1, r2)). Har bir
dronning o'z me'yori uchun yetarli bo'sh soati bo'lishi va
umumiy taqvimda ikkala me'yor uchun birga yetarli soat
bo'lishi kerak. Shu uchta tekshiruv yetarli, chunki faqat
bitta dron ishlata oladigan soatlar avval o'sha dronga
beriladi, ikkalasi ishlata oladigan soatlar esa qolganini
to'ldiradi. Yaroqlilik t bo'yicha monoton, shuning uchun
ikkilik qidiruv eng kichik yaroqli soatni topadi.
"""

from typing import List


class Solution:
    def minimumTime(self, d: List[int], r: List[int]) -> int:
        from math import gcd

        d1, d2 = d
        r1, r2 = r
        lcm = r1 // gcd(r1, r2) * r2

        def ok(t):
            a1 = t - t // r1
            a2 = t - t // r2
            both = t - t // lcm
            return a1 >= d1 and a2 >= d2 and both >= d1 + d2

        lo, hi = 1, 1
        while not ok(hi):
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
