"""
3464. Maximize the Distance Between Points on a Square
https://leetcode.com/problems/maximize-the-distance-between-points-on-a-square/

Pattern: Perimeter unwrap, binary search min distance
Time: O(m k log m log side)  Space: O(m)
Pick k boundary points so the minimum Manhattan distance is
as large as possible. side ≤ 1e9, m ≤ 1.5e4, k ≤ 25.

EN:
Map every boundary point to its position on the unfolded
perimeter, then double the sorted list so a circular placement
can be checked as a linear walk. Binary search the candidate
minimum distance d. For a fixed d, try every start and greedily
take the next point at least d ahead with bisect; the last pick
must still leave room d before wrapping back to the start. The
largest feasible d is the answer.

UZ:
Har bir chegaraviy nuqtani yoyilgan perimetrdagi o'rniga
ko'chiramiz, keyin saralangan ro'yxatni ikki baravar qilib
aylanma joylashuvni chiziqli yurish sifatida tekshiramiz.
Nomzod minimal masofa d ni ikkilik qidiruv bilan topamiz.
Mahkam d uchun har bir startni sinab, bisect bilan kamida
d oldindagi keyingi nuqtani ochko'zlik bilan olamiz; oxirgi
tanlov startga qaytishdan oldin yana d joy qoldirishi kerak.
Eng katta mumkin bo'lgan d javobdir.
"""

from typing import List


class Solution:
    def maxDistance(self, side: int, points: List[List[int]], k: int) -> int:
        import bisect

        peri = 4 * side

        def to_pos(x, y):
            if y == 0:
                return x
            if x == side:
                return side + y
            if y == side:
                return 2 * side + (side - x)
            return 3 * side + (side - y)

        P = sorted(to_pos(x, y) for x, y in points)
        m = len(P)
        P2 = P + [p + peri for p in P]

        def ok(d):
            for i in range(m):
                idx = i
                cur = P[i]
                good = True
                for _ in range(1, k):
                    target = cur + d
                    lo = bisect.bisect_left(P2, target, idx + 1, i + m)
                    if lo >= i + m:
                        good = False
                        break
                    idx = lo
                    cur = P2[idx]
                if good and cur + d <= P[i] + peri:
                    return True
            return False

        lo, hi = 0, 2 * side
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ok(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo
