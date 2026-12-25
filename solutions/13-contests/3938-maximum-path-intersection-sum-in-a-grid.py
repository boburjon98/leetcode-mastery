"""
3938. Maximum Path Intersection Sum in a Grid
https://leetcode.com/problems/maximum-path-intersection-sum-in-a-grid/

Pattern: Row and column maximum subarray
Time: O(m · n)  Space: O(max(m, n))
Maximize the sum of cells shared by one right/down path and one
right/up path. m · n ≤ 5e5, so the scan must be linear.

EN:
A right/down path and a right/up path can meet on a straight run of
one row or one column. On every row and every column, take the
maximum subarray sum whose length is at least 2. That covers a shared
segment that the two paths enter and leave. A single cell can be the
whole intersection only when it is strictly inside the grid, away
from the border, so also take the largest such cell. The answer is
the best value among these candidates.

UZ:
O'ng/past yo'l va o'ng/yuqori yo'l bitta qator yoki bitta ustundagi
to'g'ri bo'lakda uchrashishi mumkin. Har qator va har ustunda
uzunligi kamida 2 bo'lgan eng katta qism massiv yig'indisini olamiz.
Bu ikki yo'l kirib chiqadigan umumiy bo'lakni qoplaydi. Bitta katak
butun kesishma faqat to'rning ichida, chegaradan uzoqda bo'lganda
bo'la oladi, shuning uchun shunday kataklarning eng kattasini ham
olamiz. Javob shu nomzodlar orasidagi eng yaxshi qiymat.
"""


class Solution:
    def maxScore(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def max_len2(arr):
            if len(arr) < 2:
                return None
            pref = [0]
            for x in arr:
                pref.append(pref[-1] + x)
            best = None
            mn = pref[0]
            for j in range(1, len(arr)):
                s = pref[j + 1] - mn
                best = s if best is None else max(best, s)
                mn = min(mn, pref[j])
            return best

        best = -10**18

        def consider(arr, interior, inner_lo, inner_hi):
            nonlocal best
            v = max_len2(arr)
            if v is not None and v > best:
                best = v
            if interior:
                for i in range(inner_lo, inner_hi):
                    if arr[i] > best:
                        best = arr[i]

        for r in range(m):
            consider(grid[r], 0 < r < m - 1, 1, n - 1)
        for c in range(n):
            consider([grid[r][c] for r in range(m)], 0 < c < n - 1, 1, m - 1)
        return best
