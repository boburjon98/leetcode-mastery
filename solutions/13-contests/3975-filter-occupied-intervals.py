"""
3975. Filter Occupied Intervals
https://leetcode.com/problems/filter-occupied-intervals/

Pattern: Merge intervals + clip free window
Time: O(n log n)  Space: O(n)
Merge touching/overlapping occupied, then cut out [freeStart, freeEnd].

EN:
    Sort and merge when next start ≤ prev end + 1. For each merged [a,b],
    keep [a, freeStart-1] and/or [freeEnd+1, b] if those pieces are nonempty;
    keep whole interval if it misses the free window.

UZ:
Saralab, keyingi start ≤ oldingi end+1 bo'lsa birlashtiramiz. Har [a,b]
uchun free oynasidan tashqari qismlarni ([a, freeStart-1] va/yoki
[freeEnd+1, b]) saqlaymiz; oyna bilan kesishmasa butun intervalni qoldiramiz.
"""

from typing import List


class Solution:
    def filterOccupiedIntervals(
        self,
        occupiedIntervals: List[List[int]],
        freeStart: int,
        freeEnd: int,
    ) -> List[List[int]]:
        iv = sorted(occupiedIntervals)
        merged: List[List[int]] = []
        for a, b in iv:
            if not merged or a > merged[-1][1] + 1:
                merged.append([a, b])
            else:
                merged[-1][1] = max(merged[-1][1], b)

        out: List[List[int]] = []
        for a, b in merged:
            if b < freeStart or a > freeEnd:
                out.append([a, b])
                continue
            if a < freeStart:
                out.append([a, freeStart - 1])
            if b > freeEnd:
                out.append([freeEnd + 1, b])
        return out
