"""
3609. Minimum Moves to Reach Target in Grid
https://leetcode.com/problems/minimum-moves-to-reach-target-in-grid/

Pattern: Reverse the unique predecessor of the larger coordinate
Time: O(log(tx + ty))  Space: O(log(tx + ty))
From (x, y) a move adds max(x, y) to one coordinate. Coordinates
can be 1e9, so a forward search is impossible. Return the minimum
moves from the start to the target, or -1 if the target is unreachable.

EN:
Coordinates only grow, so the search walks backward from the target.
When one coordinate is strictly larger, the last move increased that
coordinate. If it is at least twice the other, undo by halving it, and
only an even value can be undone that way. Otherwise the previous
value is the larger coordinate minus the smaller one. When the two
coordinates are equal, the last move started from an axis, so both
(0, x) and (x, 0) are tried. The walk stops on the start, and it
fails if a coordinate drops below the start or both become zero.

UZ:
Koordinatalar faqat o'sadi, shuning uchun qidiruv maqsaddan orqaga
yuradi. Bitta koordinata qat'iy kattaroq bo'lsa, oxirgi yurish shu
koordinatani oshirgan. Agar u boshqasining kamida ikki baravari
bo'lsa, uni yarmiga bo'lib bekor qilamiz va faqat juft qiymat shunday
bekor qilinadi. Aks holda oldingi qiymat kattaroq koordinatadan
kichigini ayirishdir. Ikki koordinata teng bo'lsa, oxirgi yurish
o'qdan boshlangan, shuning uchun (0, x) va (x, 0) ikkalasi ham
sinaladi. Yurish boshlanishda to'xtaydi, koordinata boshlanishdan
pastga tushsa yoki ikkalasi nol bo'lsa, muvaffaqiyatsiz bo'ladi.
"""


class Solution:
    def minMoves(self, sx: int, sy: int, tx: int, ty: int) -> int:
        def pred_larger(a: int, b: int):
            # reverse a move that increased the strictly larger coordinate a, other is b
            if a >= 2 * b:
                if a % 2 == 0:
                    return a // 2
                return None
            if a >= b:
                return a - b
            return None

        def search(x: int, y: int, steps: int) -> int:
            if x == sx and y == sy:
                return steps
            if x < sx or y < sy:
                return -1
            if x == 0 and y == 0:
                return -1
            if x > y:
                px = pred_larger(x, y)
                if px is None:
                    return -1
                return search(px, y, steps + 1)
            if y > x:
                py = pred_larger(y, x)
                if py is None:
                    return -1
                return search(x, py, steps + 1)
            # x == y > 0: last move left an axis
            best = -1
            for nx, ny in ((0, x), (x, 0)):
                r = search(nx, ny, steps + 1)
                if r != -1 and (best == -1 or r < best):
                    best = r
            return best

        return search(tx, ty, 0)
