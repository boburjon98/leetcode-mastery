"""
4034. Minimum Bishop Moves to Reach Target
https://leetcode.com/problems/minimum-bishop-moves-to-reach-target/

Pattern: Bishop color and diagonal check
Time: O(1)  Space: O(1)
On an empty 8 by 8 board, return the fewest bishop moves from
source to target, or -1 if the target is unreachable.

EN:
A bishop stays on squares of one color, so a target of the
other color is impossible. If the two squares share a diagonal,
one move is enough. Otherwise two moves always suffice on an
empty board: the bishop can change to the other diagonal of the
same color and then land on the target.

UZ:
Fil bir rangdagi kataklarda qoladi, shuning uchun boshqa
rangdagi nishon mumkin emas. Ikki katak bitta diagonalda bo'lsa,
bitta yurish yetadi. Aks holda bo'sh taxtada ikki yurish har
doim yetadi: fil shu rangdagi boshqa diagonalga o'tib, keyin
nishonga tushadi.
"""


class Solution:
    def minBishopMoves(self, source: list[int], target: list[int]) -> int:
        sr, sc = source
        tr, tc = target
        if (sr + sc) % 2 != (tr + tc) % 2:
            return -1
        if abs(sr - tr) == abs(sc - tc):
            return 1
        return 2
