"""
3449. Maximize the Minimum Game Score
https://leetcode.com/problems/maximize-the-minimum-game-score/

Pattern: Binary search the minimum score, then greedy left-to-right visits
Time: O(n log (min(points) * m))  Space: O(n)
Start left of the array and make at most m steps. Each landing on
i adds points[i] to gameScore[i]. Maximize the minimum gameScore.
n ≤ 5e4, m ≤ 1e9, points[i] ≤ 1e6.

EN:
Binary search the target minimum. For that target, each index
needs ceil(target / points[i]) visits. Walk left to right. The
first visit to index 0 costs one move. If the current index is
still short, bounce back and forth to collect the missing visits;
each extra visit costs two moves. Then step forward once. If a
bounce already covers the next index enough times, or the walk
finishes the last index within m moves, the target is feasible.

UZ:
Maqsadli minimum ballni ikkilik qidiruv bilan tanlaymiz. Shu
maqsad uchun har bir indeks ceil(target / points[i]) marta
tashrif talab qiladi. Chapdan o'ngga yuramiz. 0-indeksga birinchi
tashrif bitta yurish. Joriy indeks hali yetmasa, yetishmayotgan
tashriflar uchun oldinga-orqaga qaytamiz; har bir qo'shimcha
tashrif ikki yurish. Keyin bir marta oldinga o'tamiz. Agar
qaytish keyingi indeksni yetarlicha qoplasa, yoki yurish oxirgi
indeksni m ta harakat ichida tugatsa, maqsad mumkin.
"""

from typing import List


class Solution:
    def maxScore(self, points: List[int], m: int) -> int:
        n = len(points)

        def ok(val: int) -> bool:
            if val == 0:
                return True
            need = [(val + p - 1) // p for p in points]
            moves = 1
            visits = 1
            for i in range(n):
                if visits < need[i]:
                    extra = need[i] - visits
                    moves += 2 * extra
                    if moves > m:
                        return False
                    if i == n - 1:
                        return True
                    if i + 1 == n - 1 and extra >= need[n - 1]:
                        return True
                    moves += 1
                    visits = extra + 1
                else:
                    if i == n - 1:
                        return True
                    moves += 1
                    visits = 1
                if moves > m:
                    return False
            return True

        lo, hi = 0, min(points) * m
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ok(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo
