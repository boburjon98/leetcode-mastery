"""
4012. Count of Unfinished Tasks After Each Shift
https://leetcode.com/problems/count-of-unfinished-tasks-after-each-shift/

Pattern: Prefix sums + binary search
Time: O(n + m log n)  Space: O(n)
Work carries across shifts; finishing all tasks restarts from task 0.

EN:
    pref[i] = time to finish the first i tasks. Accumulate done across
    shifts; if done+s clears the remaining queue, answer 0 and reset done.
    Else done += s and unfinished = n − (last fully finished index via
    bisect_right on pref).

UZ:
pref[i] — birinchi i ta vazifani tugatish vaqti. done ni shiftlar bo'ylab
yig'amiz; done+s qolgan navbatni yopsa 0 va done=0. Aks holda done+=s,
tugallanmagan = n − (pref bo'yicha bisect_right bilan oxirgi to'liq indeks).
"""

import bisect
from typing import List


class Solution:
    def countTasks(self, tasks: List[int], shifts: List[int]) -> List[int]:
        n = len(tasks)
        pref = [0] * (n + 1)
        for i in range(n):
            pref[i + 1] = pref[i] + tasks[i]
        total = pref[n]
        done = 0
        ans = []
        for s in shifts:
            if s >= total - done:
                ans.append(0)
                done = 0
            else:
                done += s
                i = bisect.bisect_right(pref, done) - 1
                ans.append(n - i)
        return ans
