"""
3809. Best Reachable Tower
https://leetcode.com/problems/best-reachable-tower/

Pattern: Scan towers by Manhattan distance, then quality and coordinates
Time: O(n)  Space: O(1)
A tower is reachable when its Manhattan distance from the center
is at most radius. n ≤ 1e5.

EN:
Walk every tower and skip it when |x - cx| + |y - cy| is greater
than radius. Among the reachable towers, keep the one with the
largest quality. If two towers share that quality, keep the
lexicographically smaller coordinate: smaller x, or the same x
and smaller y. If no tower is reachable, return [-1, -1].

UZ:
Har bir minorani ko'rib chiqamiz va |x - cx| + |y - cy| radiusdan
katta bo'lsa, uni o'tkazib yuboramiz. Yetib boriladigan minoralar
orasida sifati eng kattasini saqlaymiz. Ikki minoraning sifati
teng bo'lsa, leksikografik kichikroq koordinatani saqlaymiz:
kichikroq x, yoki bir xil x va kichikroq y. Hech bir minora
yetib borilmasa, [-1, -1] qaytaramiz.
"""

from typing import List


class Solution:
    def bestTower(self, towers: List[List[int]], center: List[int], radius: int) -> List[int]:
        cx, cy = center
        best_q = -1
        best = [-1, -1]
        for x, y, q in towers:
            if abs(x - cx) + abs(y - cy) > radius:
                continue
            if q > best_q or (q == best_q and (x < best[0] or (x == best[0] and y < best[1]))):
                best_q = q
                best = [x, y]
        return best
