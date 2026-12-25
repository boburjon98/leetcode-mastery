"""
3776. Minimum Moves to Balance Circular Array
https://leetcode.com/problems/minimum-moves-to-balance-circular-array/

Pattern: Feed the only deficit from the closest surplus
Time: O(n log n)  Space: O(n)
At most one balance is negative. One move sends 1 unit to a
neighbor on the circle. Return the fewest moves until every
balance is non-negative, or -1 if the total is negative.
n ≤ 1e5, |balance[i]| ≤ 1e9.

EN:
If the total balance is negative, no sequence of moves can
repair the deficit. If nothing is negative, no move is needed.
Otherwise collect every positive balance with its circular
distance to the negative index, and use the closest surplus
first. Each unit taken from distance d costs d moves. Stop when
the deficit is filled.

UZ:
Umumiy balans manfiy bo'lsa, hech qanday yurishlar ketma-ketligi
kamomadni tuzata olmaydi. Hech narsa manfiy bo'lmasa, yurish
kerak emas. Aks holda har bir musbat balansni manfiy indeksgacha
aylanma masofasi bilan yig'amiz va avval eng yaqin zaxirani
ishlatamiz. d masofadan olingan har bir birlik d ta yurish
turadi. Kamomad to'lganda to'xtaymiz.
"""

from typing import List


class Solution:
    def minMoves(self, balance: List[int]) -> int:
        if sum(balance) < 0:
            return -1
        n = len(balance)
        neg = -1
        for i, x in enumerate(balance):
            if x < 0:
                neg = i
                break
        if neg < 0:
            return 0
        need = -balance[neg]
        donors = []
        for i, x in enumerate(balance):
            if i == neg or x <= 0:
                continue
            dist = min((i - neg) % n, (neg - i) % n)
            donors.append((dist, x))
        donors.sort()
        moves = 0
        for dist, amount in donors:
            take = amount if amount < need else need
            moves += take * dist
            need -= take
            if need == 0:
                break
        return moves
