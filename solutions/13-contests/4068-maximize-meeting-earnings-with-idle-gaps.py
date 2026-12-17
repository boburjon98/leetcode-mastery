"""
4068. Maximize Meeting Earnings with Idle Gaps
https://leetcode.com/problems/maximize-meeting-earnings-with-idle-gaps/

Pattern: Sort + DP + binary search (prefix max)
Time: O(n log n)  Space: O(n)
Non-overlapping meetings; also earn (start − prev_end) idle between them.

EN:
    Sort by end. f[i] = best earnings ending at meeting i. Alone: revenue.
    If previous j ends ≤ start_i: f[i] = revenue + start + max_j(f[j]−end_j).
    Maintain pre_max[k] = max_{j<k}(f[j]−end_j); bisect_right finds the
    eligible prefix. Answer is max f[i].

UZ:
End bo'yicha sort. f[i] — i-uchrashuvda tugaydigan eng yaxshi daromad.
Yolg'iz: revenue. Oldingi j end ≤ start_i bo'lsa:
f[i] = revenue + start + max_j(f[j]−end_j). pre_max[k] = max_{j<k}(f[j]−end_j);
bisect_right mos prefixni topadi. Javob — max f[i].
"""

from bisect import bisect_right
from math import inf
from typing import List


class Solution:
    def maxEarnings(self, meetings: List[List[int]]) -> int:
        n = len(meetings)
        meetings.sort(key=lambda x: x[1])

        pre_max = [-inf] * (n + 1)
        ans = 0

        for i, (start, end, revenue) in enumerate(meetings):
            val = revenue
            if start >= meetings[0][1]:
                j = bisect_right(meetings, start, hi=i, key=lambda x: x[1])
                val += pre_max[j] + start

            ans = max(ans, val)
            pre_max[i + 1] = max(pre_max[i], val - end)

        return ans
