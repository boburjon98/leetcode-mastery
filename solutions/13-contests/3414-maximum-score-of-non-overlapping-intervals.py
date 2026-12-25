"""
3414. Maximum Score of Non-overlapping Intervals
https://leetcode.com/problems/maximum-score-of-non-overlapping-intervals/

Pattern: Weighted interval DP for at most four choices
Time: O(n log n)  Space: O(n)
Choose at most four intervals that share no point, including
a shared endpoint, and maximize the sum of their weights.
Among maximum-score choices, return the lexicographically
smallest list of original indices. n ≤ 5e4.

EN:
Sort the intervals by ending position and keep that order's
end values. For each prefix of this order and each count
from 0 to 4, store the best score and the smallest sorted
index list that achieves it. When the next interval is
considered, the skip choice copies the previous prefix.
The take choice looks up the latest earlier interval whose
end is strictly before the current start, because a shared
endpoint counts as overlap, then adds the current weight
and index to the best state that used one fewer interval.
A higher score wins, and an equal score keeps the
lexicographically smaller index list. The answer is the
best state after every interval has been considered.

UZ:
Intervallarni tugash nuqtasi bo'yicha saralaymiz va shu
tartibdagi tugash qiymatlarini saqlaymiz. Shu tartibning
har bir prefiksi va 0 dan 4 gacha har bir sanoq uchun eng
yaxshi ballni va unga erishadigan eng kichik saralangan
indeks ro'yxatini saqlaymiz. Keyingi interval ko'rilganda
o'tkazib yuborish oldingi prefiksni ko'chiradi. Olish
tanlovi tugashi joriy boshlanishdan qat'iy oldin bo'lgan
eng so'nggi oldingi intervalni topadi, chunki umumiy
uch nuqta kesishish hisoblanadi, so'ng joriy og'irlik va
indeksni bitta kam interval ishlatgan eng yaxshi holatga
qo'shadi. Yuqoriroq ball yutadi, teng ball esa
leksikografik jihatdan kichikroq indeks ro'yxatini
saqlaydi. Javob barcha intervallar ko'rib chiqilgandan
keyingi eng yaxshi holatdir.
"""

from typing import List


class Solution:
    def maximumWeight(self, intervals: List[List[int]]) -> List[int]:
        import bisect

        n = len(intervals)
        order = sorted(range(n), key=lambda i: (intervals[i][1], intervals[i]))
        ends = [intervals[i][1] for i in order]
        states = [[[0, []] for _ in range(5)] for _ in range(n + 1)]
        for i in range(n):
            idx = order[i]
            left, right, weight = intervals[idx]
            prev = bisect.bisect_left(ends, left) - 1
            for k in range(5):
                states[i + 1][k] = [states[i][k][0], states[i][k][1][:]]
            for k in range(1, 5):
                prev_score, prev_ids = states[prev + 1][k - 1]
                cand_ids = sorted(prev_ids + [idx])
                cand_score = prev_score + weight
                cur_score, cur_ids = states[i + 1][k]
                if cand_score > cur_score or (
                    cand_score == cur_score and (not cur_ids or cand_ids < cur_ids)
                ):
                    states[i + 1][k] = [cand_score, cand_ids]
        best_score, best_ids = 0, []
        for k in range(1, 5):
            score, ids = states[n][k]
            if score > best_score or (
                score == best_score and ids and (not best_ids or ids < best_ids)
            ):
                best_score, best_ids = score, ids
        return best_ids
