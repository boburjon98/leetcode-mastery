"""
4001. Aggregate Two Time Series
https://leetcode.com/problems/aggregate-two-time-series/

Pattern: Merge timestamps and take each series' next value
Time: O((n + m) log(n + m))  Space: O(n + m)
A missing timestamp uses the next later value in that series, or 0
if no later point exists. Each series has length ≤ 1e5.

EN:
Collect every timestamp that appears in either series and visit them
in increasing order. For each timestamp, advance a pointer in each
series until it reaches the first point whose time is at least the
current timestamp. That point is the series value: it is the exact
reading when the timestamp is present, and the next later reading
when the timestamp is missing. If a pointer has passed the end of
its series, that series contributes 0. The summed values form the
aggregated series.

UZ:
Ikkala seriyada uchraydigan har bir vaqt belgisini yig'amiz va
ularni o'sish tartibida ko'ramiz. Har bir vaqt belgisi uchun har
seriyadagi ko'rsatkichni vaqti joriy belgiga kamida teng bo'lgan
birinchi nuqtaga yetguncha siljitamiz. Shu nuqta seriya qiymatidir:
vaqt belgisi bor bo'lsa aniq o'qish, yo'q bo'lsa keyingi kechroq
o'qish. Ko'rsatkich seriya oxiridan o'tgan bo'lsa, bu seriya 0
qo'shadi. Yig'indi qiymatlar agregat seriyani hosil qiladi.
"""


class Solution:
    def aggregateTimeSeries(self, series1: list[list[int]], series2: list[list[int]]) -> list[list[int]]:
        times = sorted({t for t, _ in series1} | {t for t, _ in series2})
        i = j = 0
        n1, n2 = len(series1), len(series2)
        ans = []
        for t in times:
            while i < n1 and series1[i][0] < t:
                i += 1
            while j < n2 and series2[j][0] < t:
                j += 1
            v1 = series1[i][1] if i < n1 else 0
            v2 = series2[j][1] if j < n2 else 0
            ans.append([t, v1 + v2])
        return ans
