"""
4045. Count Robot Groups
https://leetcode.com/problems/count-robot-groups/

Pattern: Right-to-left greedy (car-fleet style)
Time: O(n)  Space: O(1)

EN:
Robots move right; neighbors within `distance` merge and keep the rightmost
speed. Scan right→left: skip robots already in the same initial cluster as the
right neighbor (gap ≤ distance), and skip those faster than the slowest final
group to their right (they will catch up). Otherwise start a new final group
and tighten that min speed.

UZ:
Robotlar o'ngga; masofa ≤ distance bo'lsa birlashadi, eng o'ng tezlik qoladi.
O'ngdan chapga: o'ng qo'shnisi bilan boshlang'ich klasterdagi (gap ≤ distance)
va o'ngdagi eng sekin guruhdan tezroqlarini o'tkazib yuboramiz (yetib oladi).
Aks holda yangi yakuniy guruh ochamiz va min tezlikni yangilaymiz.
"""

from typing import List


class Solution:
    def countGroups(
        self, position: List[int], speed: List[int], distance: int
    ) -> int:
        result, s = 0, float("inf")
        for i in reversed(range(len(position))):
            if (
                i + 1 < len(position) and position[i + 1] - position[i] <= distance
            ) or speed[i] > s:
                continue
            s = speed[i]
            result += 1
        return result
