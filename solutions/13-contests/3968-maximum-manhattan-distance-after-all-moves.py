"""
3968. Maximum Manhattan Distance After All Moves
https://leetcode.com/problems/maximum-manhattan-distance-after-all-moves/

Pattern: Apply fixed moves, then spend every wildcard on distance
Time: O(n)  Space: O(1)
Each '_' may become U, D, L, or R. Maximize |x| + |y| after all
moves. n ≤ 1e5.

EN:
Walk the fixed moves and track the final x and y, counting the
wildcards separately. The Manhattan distance after the fixed moves
is |x| + |y|. Each wildcard can always add 1 to that distance: move
farther along an axis that already points away from the origin, or
in any direction if both coordinates are still 0. The maximum is
therefore |x| + |y| plus the number of wildcards.

UZ:
Aniq yurishlarni bajarib, yakuniy x va y ni kuzatamiz, wildcardlarni
alohida sanaymiz. Aniq yurishlardan keyin Manhattan masofasi
|x| + |y|. Har bir wildcard bu masofaga har doim 1 qo'sha oladi:
allaqachon bosh nuqtadan uzoqlashayotgan o'q bo'ylab yanada
uzoqlashadi, yoki ikkala koordinata hali 0 bo'lsa istalgan
yo'nalishda yuradi. Shuning uchun maksimum |x| + |y| va wildcardlar
sonining yig'indisidir.
"""


class Solution:
    def maxDistance(self, moves: str) -> int:
        x = y = wild = 0
        for ch in moves:
            if ch == "R":
                x += 1
            elif ch == "L":
                x -= 1
            elif ch == "U":
                y += 1
            elif ch == "D":
                y -= 1
            else:
                wild += 1
        return abs(x) + abs(y) + wild
