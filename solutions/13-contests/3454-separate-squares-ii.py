"""
3454. Separate Squares II
https://leetcode.com/problems/separate-squares-ii/

Pattern: Sweep line with a segment tree over compressed x
Time: O(n log n)  Space: O(n)
Squares may overlap; overlapping area counts once. Return the
minimum horizontal line y that splits the union area in half.
Answers within 1e-5 are accepted. n ≤ 5e4, coordinates ≤ 1e9.

EN:
Compress every square edge on the x-axis and sweep events at
each square bottom and top. A segment tree tracks how much of
the x-axis is covered, so each horizontal slab contributes
covered width times height to the union area. After the total
area is known, sweep again and stop at the lowest y where the
area below the line reaches half. Inside a slab the covered
width is constant, so that y is a linear interpolation.

UZ:
Har bir kvadrat chetini x o'qida siqib, har bir kvadrat pastki
va yuqori tomonidagi hodisalarni supuramiz. Segment daraxti
x o'qining qancha qismi yopilganini saqlaydi, shuning uchun
har bir gorizontal tasma yopilgan kenglikni balandlikka
ko'paytirib birlashma yuzasiga qo'shadi. Umumiy yuza ma'lum
bo'lgach, yana supuramiz va chiziq ostidagi yuza yarmiga
yetadigan eng past y da to'xtaymiz. Tasma ichida yopilgan
kenglik o'zgarmas, shuning uchun bu y chiziqli interpolatsiya
bilan topiladi.
"""

from typing import List


class Solution:
    def separateSquares(self, squares: List[List[int]]) -> float:
        xs = []
        events = []
        for x, y, l in squares:
            xs.append(x)
            xs.append(x + l)
            events.append((y, 1, x, x + l))
            events.append((y + l, -1, x, x + l))
        xs = sorted(set(xs))
        xid = {v: i for i, v in enumerate(xs)}
        m = len(xs) - 1
        cover = [0] * (4 * max(m, 1))
        length = [0] * (4 * max(m, 1))

        def upd(idx, l, r, ql, qr, val):
            if qr <= l or r <= ql:
                return
            if ql <= l and r <= qr:
                cover[idx] += val
            else:
                mid = (l + r) // 2
                upd(idx * 2, l, mid, ql, qr, val)
                upd(idx * 2 + 1, mid, r, ql, qr, val)
            if cover[idx] > 0:
                length[idx] = xs[r] - xs[l]
            elif r - l == 1:
                length[idx] = 0
            else:
                length[idx] = length[idx * 2] + length[idx * 2 + 1]

        events.sort()
        # total union area via one sweep
        area = 0
        prev = events[0][0]
        i = 0
        n = len(events)
        while i < n:
            y = events[i][0]
            width = length[1] if m else 0
            area += width * (y - prev)
            while i < n and events[i][0] == y:
                _, val, x1, x2 = events[i]
                upd(1, 0, m, xid[x1], xid[x2], val)
                i += 1
            prev = y

        target = area / 2
        cover = [0] * (4 * max(m, 1))
        length = [0] * (4 * max(m, 1))
        below = 0
        prev = events[0][0]
        i = 0
        while i < n:
            y = events[i][0]
            width = length[1] if m else 0
            slab = width * (y - prev)
            if width > 0 and below + slab >= target:
                return prev + (target - below) / width
            below += slab
            while i < n and events[i][0] == y:
                _, val, x1, x2 = events[i]
                upd(1, 0, m, xid[x1], xid[x2], val)
                i += 1
            prev = y
        return float(prev)
