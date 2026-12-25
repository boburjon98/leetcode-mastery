"""
4086. Minimum Interval Selection to Cover Target Intervals
https://leetcode.com/problems/minimum-interval-selection-to-cover-target-intervals/

Pattern: Sort + greedy farthest cover (jump-game on intervals)
Time: O(n log n + m log m)  Space: O(1) extra beyond sort
n = |available|, m = |target|

EN:
Sort both lists by left endpoint. Sweep targets left-to-right keeping `cur` =
rightmost covered point. For target [l,r], while cur < r the next required
real point is uncover = max(l, cur) (gaps between targets need no cover).
Among available intervals with left ≤ uncover (one pointer), pick the farthest
right endpoint; if that cannot reach uncover or cannot extend past cur,
impossible. Each pick advances cur and counts +1.

UZ:
Ikkalasini ham chap uchi bo'yicha saralaymiz. Targetlarni chapdan o'ngga
skan qilib, `cur` — eng o'ng qoplangan nuqta. [l,r] uchun cur < r bo'lsa,
keyingi kerakli nuqta uncover = max(l, cur) (targetlar orasidagi bo'shliq
kerak emas). left ≤ uncover bo'lgan available lar orasidan eng uzoq o'ngni
tanlaymiz; uncover ga yetmasa yoki cur dan oshmasa — imkonsiz. Har tanlov
cur ni siljitadi, +1.
"""

from typing import List


class Solution:
    def minSelection(
        self,
        availableIntervals: List[List[int]],
        targetIntervals: List[List[int]],
    ) -> int:
        availableIntervals.sort()
        targetIntervals.sort()
        ans = cur = i = 0
        for l, r in targetIntervals:
            while cur < r:
                uncover = max(l, cur)
                nxt = cur
                while i < len(availableIntervals) and availableIntervals[i][0] <= uncover:
                    nxt = max(nxt, availableIntervals[i][1])
                    i += 1
                if nxt < uncover or nxt == cur:
                    return -1
                cur = nxt
                ans += 1
        return ans
