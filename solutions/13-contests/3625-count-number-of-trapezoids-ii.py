"""
3625. Count Number of Trapezoids II
https://leetcode.com/problems/count-number-of-trapezoids-ii/

Pattern: Group parallel segments by slope, then drop double-counted parallelograms
Time: O(n^2)  Space: O(n^2)
Four distinct points form a trapezoid when the convex quadrilateral
has at least one pair of parallel sides. n ≤ 500.

EN:
Normalize every segment direction and record the line intercept, so
segments that share a slope are grouped by the line they lie on. For
one slope, each line contributes a segment count. Choosing two of
those segments on different lines gives four points of a trapezoid.
A parallelogram has two pairs of parallel sides, so that choice
counts it twice. Count parallelograms by pairing segments that share
a midpoint but not a slope, then subtract that count from the
trapezoid total.

UZ:
Har bir kesma yo'nalishini normallashtiramiz va chiziq kesishmasini
yozamiz, shunda bir xil qiyalikdagi kesmalar yotgan chizig'i bo'yicha
guruhlanadi. Bitta qiyalik uchun har bir chiziq kesmalar sonini
beradi. Turli chiziqlardan ikkita shunday kesma tanlash trapetsiya
nuqtalarini beradi. Parallelogramning ikki juft parallel tomoni bor,
shuning uchun bu tanlov uni ikki marta sanaydi. Parallelogramlarni
bir xil o'rta nuqtaga ega, lekin qiyaligi turlicha kesmalarni
juftlab sanaymiz va shu sonni trapetsiyalar yig'indisidan ayiramiz.
"""


class Solution:
    def countTrapezoids(self, points: list[list[int]]) -> int:
        from math import gcd
        from collections import defaultdict

        n = len(points)

        def norm(dx, dy):
            g = gcd(dx, dy)
            dx //= g
            dy //= g
            if dx < 0 or (dx == 0 and dy < 0):
                dx, dy = -dx, -dy
            return dx, dy

        # slope -> line intercept -> point count
        slopes = defaultdict(lambda: defaultdict(int))
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dx, dy = norm(x2 - x1, y2 - y1)
                # counted later from points; skip pair loop
        # group points onto lines per slope by checking pairs is unnecessary:
        # a line is determined by slope through points. Build lines by slope of every pair is ok n=500.
        lines = defaultdict(lambda: defaultdict(set))
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                dx, dy = norm(points[j][0] - x1, points[j][1] - y1)
                intercept = dx * y1 - dy * x1
                lines[(dx, dy)][intercept].add(i)
                lines[(dx, dy)][intercept].add(j)

        total = 0
        for slope, mp in lines.items():
            counts = []
            for pts in mp.values():
                p = len(pts)
                if p >= 2:
                    counts.append(p * (p - 1) // 2)
            s = sum(counts)
            sq = sum(c * c for c in counts)
            total += (s * s - sq) // 2

        mids = defaultdict(lambda: defaultdict(int))
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dx, dy = norm(x2 - x1, y2 - y1)
                mids[(x1 + x2, y1 + y2)][(dx, dy)] += 1
        para = 0
        for slope_counts in mids.values():
            s = sum(slope_counts.values())
            sq = sum(c * c for c in slope_counts.values())
            para += (s * s - sq) // 2
        return total - para
