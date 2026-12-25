"""
4061. Minimum Queen Moves to Reach Target
https://leetcode.com/problems/minimum-queen-moves-to-reach-target/

Pattern: Chess geometry case split
Time: O(1)  Space: O(1)
Empty 8×8 board; queen answer is only 0, 1, or 2.

EN:
    Same square → 0. Same row, column, or diagonal → 1. Otherwise always 2
    (e.g. go via (sr, tc) then down/up the column); the board is empty so both
    legs are legal.

UZ:
Bir xil katak → 0. Bir qator, ustun yoki diagonal → 1. Aks holda doim 2
(masalan (sr, tc) orqali, keyin ustun bo'ylab); doska bo'sh — ikkala qadam
ham yaroqli.
"""

from typing import List


class Solution:
    def minQueenMoves(self, source: List[int], target: List[int]) -> int:
        sr, sc = source
        tr, tc = target
        if sr == tr and sc == tc:
            return 0
        if sr == tr or sc == tc or abs(sr - tr) == abs(sc - tc):
            return 1
        return 2
