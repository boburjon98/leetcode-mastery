"""
3923. Minimum Generations to Target Point
https://leetcode.com/problems/minimum-generations-to-target-point/

Pattern: Generation simulation on a tiny grid
Time: O(G · P²)  Space: O(P)
Find the first generation that produces the target midpoint.
Coordinates stay in 0..6, so at most 343 distinct points appear.

EN:
Generation 0 is the initial set. If the target is already there,
return 0. If fewer than two distinct points exist, no pair can be
formed, so return -1. Each later generation considers every pair of
points seen so far and adds the floor midpoint of each pair when that
point is new. The first generation that contains the target is the
answer. If a generation adds nothing, the target cannot appear later,
so return -1. The coordinate box is tiny, and a generation cap is only
a safety stop.

UZ:
0-avlod boshlang'ich to'plam. Nishon allaqachon shu yerda bo'lsa, 0
qaytaramiz. Ikkitadan kam turli nuqta bo'lsa, juftlik tuzib bo'lmaydi,
shuning uchun -1 qaytaramiz. Keyingi har avlod shu paytgacha ko'rilgan
har juftlikni ko'rib chiqadi va juftlikning pastga yaxlitlangan o'rta
nuqtasini, agar u yangi bo'lsa, qo'shadi. Nishonni o'z ichiga olgan
birinchi avlod javob. Avlod hech narsa qo'shmasa, nishon keyin ham
paydo bo'lolmaydi, shuning uchun -1 qaytaramiz. Koordinata qutisi
juda kichik, avlod chegarasi esa faqat xavfsizlik to'xtashi.
"""


class Solution:
    def minGenerations(self, points: list[list[int]], target: list[int]) -> int:
        start = {tuple(p) for p in points}
        tgt = tuple(target)
        if tgt in start:
            return 0
        if len(start) < 2:
            return -1
        seen = set(start)
        gen = 0
        cur = set(start)
        while True:
            gen += 1
            pts = list(seen)
            nxt = set()
            for i in range(len(pts)):
                x1, y1, z1 = pts[i]
                for j in range(i + 1, len(pts)):
                    x2, y2, z2 = pts[j]
                    c = ((x1 + x2) // 2, (y1 + y2) // 2, (z1 + z2) // 2)
                    if c not in seen:
                        nxt.add(c)
            if not nxt:
                return -1
            if tgt in nxt:
                return gen
            seen |= nxt
            # safety: coordinate box is tiny
            if gen > 40:
                return -1
