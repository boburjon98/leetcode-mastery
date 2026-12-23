"""
3382. Maximum Area Rectangle With Point Constraints II
https://leetcode.com/problems/maximum-area-rectangle-with-point-constraints-ii/

Pattern: Sweep vertical sides and reject a blocked y-range
Time: O(n log n)  Space: O(n)
Find the maximum area axis-aligned rectangle whose four corners
are given points and whose interior and border contain no other
given point. Return -1 if none exists. n ≤ 2e5.

EN:
Sort the points by x and compress the y coordinates. Sweep
columns from left to right. On one column, only consecutive y
values can be the vertical side of an empty rectangle, because a
point between them would sit on the border. Remember the last x
where each consecutive y pair appeared. When the same pair
appears again, a segment tree of the rightmost x at each y tells
whether any later point lies inside that y range. If the range
maximum is still the previous x, the rectangle is empty and its
area is the width times the height. Keep the maximum valid area.

UZ:
Nuqtalarni x bo'yicha saralaymiz va y koordinatalarni siqamiz.
Ustunlarni chapdan o'ngga ko'rib chiqamiz. Bitta ustunda faqat
ketma-ket y qiymatlar bo'sh to'rtburchakning vertikal tomoni
bo'la oladi, chunki ular orasidagi nuqta chegarada yotadi. Har
bir ketma-ket y jufti oxirgi marta uchragan x ni eslab qolamiz.
Shu juft yana uchraganda, har bir y dagi eng o'ng x ni saqlagan
segment daraxti shu y oralig'ida keyinroq nuqta bor-yo'qligini
aytadi. Oraliq maksimumi hali oldingi x bo'lsa, to'rtburchak
bo'sh va uning yuzi eni karra bo'yi. Eng katta yaroqli yuzni
saqlaymiz.
"""

from typing import List


class Solution:
    def maxRectangleArea(self, xCoord: List[int], yCoord: List[int]) -> int:
        pts = sorted(zip(xCoord, yCoord))
        ys = sorted(set(yCoord))
        yid = {y: i for i, y in enumerate(ys)}
        m = len(ys)
        size = 1
        while size < m:
            size *= 2
        tree = [-1] * (2 * size)

        def update(i: int, val: int) -> None:
            i += size
            tree[i] = val
            i //= 2
            while i:
                tree[i] = max(tree[i * 2], tree[i * 2 + 1])
                i //= 2

        def query(left: int, right: int) -> int:
            left += size
            right += size
            best = -1
            while left <= right:
                if left & 1:
                    best = max(best, tree[left])
                    left += 1
                if not right & 1:
                    best = max(best, tree[right])
                    right -= 1
                left //= 2
                right //= 2
            return best

        last = {}
        ans = -1
        i = 0
        n = len(pts)
        while i < n:
            x = pts[i][0]
            col = []
            while i < n and pts[i][0] == x:
                col.append(pts[i][1])
                i += 1
            col.sort()
            for low, high in zip(col, col[1:]):
                key = (low, high)
                if key in last:
                    prev = last[key]
                    if query(yid[low], yid[high]) == prev:
                        ans = max(ans, (x - prev) * (high - low))
                last[key] = x
            for y in col:
                update(yid[y], x)
        return ans
