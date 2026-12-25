"""
4024. Nearest Available Drone
https://leetcode.com/problems/nearest-available-drone/

Pattern: Linear scan + Manhattan range
Time: O(n)  Space: O(1)
Nearest reachable drone by |dx|+|dy| ≤ range; tie → smallest index.

EN:
    Walk drones left→right. Keep the min distance among drones that can
    reach the target. Update only on a strictly smaller distance so ties
    keep the earlier index. No reachable drone → −1.

UZ:
Dronlarni chapdan o'ngga ko'rib chiqamiz. Targetga yetadiganlar orasida
min masofani saqlaymiz. Faqat qat'iy kichikroq masofada yangilaymiz —
teng bo'lsa kichik indeks. Yetadigan yo'q → −1.
"""

from typing import List


class Solution:
    def nearestDrone(self, drones: List[List[int]], target: List[int]) -> int:
        tx, ty = target
        best_d = None
        best_i = -1
        for i, (x, y, r) in enumerate(drones):
            d = abs(x - tx) + abs(y - ty)
            if d <= r and (best_d is None or d < best_d):
                best_d = d
                best_i = i
        return best_i
