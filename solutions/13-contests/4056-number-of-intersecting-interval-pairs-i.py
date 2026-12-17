"""
4056. Number of Intersecting Interval Pairs I
https://leetcode.com/problems/number-of-intersecting-interval-pairs-i/

Pattern: Brute force pairs
Time: O(n²)  Space: O(1)
Closed intervals; share an endpoint counts as intersect. n ≤ 100.

EN:
    Enumerate all index pairs (i, j). [a,b] and [c,d] intersect iff
    a ≤ d and c ≤ b. Count true pairs.

UZ:
Barcha (i, j) juftliklarini tekshiramiz. [a,b] va [c,d] kesishadi
agar a ≤ d va c ≤ b. Haqiqiy juftliklarni sanaymiz.
"""

from typing import List


class Solution:
    def countIntersectingIntervals(self, intervals: List[List[int]]) -> int:
        n = len(intervals)
        ans = 0
        for i in range(n):
            for j in range(i + 1, n):
                a, b = intervals[i]
                c, d = intervals[j]
                if a <= d and c <= b:
                    ans += 1
        return ans
