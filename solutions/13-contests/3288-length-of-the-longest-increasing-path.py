"""
3288. Length of the Longest Increasing Path
https://leetcode.com/problems/length-of-the-longest-increasing-path/

Pattern: Split at the required point and run a 2D LIS on each side
Time: O(n log n)  Space: O(n)
A path is increasing when both x and y strictly increase.
Return the longest such path that contains coordinates[k].
n ≤ 1e5.

EN:
Any increasing path through the required point is a chain of
points strictly below-left of it, then that point, then a chain
of points strictly above-right of it. Each side is a longest
increasing subsequence in two dimensions. Sort those points by
x ascending and, for the same x, by y descending, so two points
with equal x cannot both be chosen. Then a patience LIS on y,
using bisect_left, keeps the chain strictly increasing in y.
The two lengths plus the required point give the answer.

UZ:
Kerakli nuqtadan o'tadigan har qanday o'suvchi yo'l undan
qat'iy chap-pastdagi nuqtalar zanjiri, keyin shu nuqta, keyin
qat'iy o'ng-yuqoridagi nuqtalar zanjiridir. Har bir tomon
ikki o'lchamli eng uzun o'suvchi qismketma-ketlikdir. Shu
nuqtalarni x bo'yicha o'sish tartibida, bir xil x da esa y
bo'yicha kamayish tartibida saralaymiz, shunda bir xil x li
ikki nuqta birga tanlanmaydi. Keyin y ustida bisect_left
bilan patience LIS zanjirni y bo'yicha qat'iy o'suvchi
qiladi. Ikki uzunlik va kerakli nuqta javobni beradi.
"""


from typing import List
from bisect import bisect_left


class Solution:
    def maxPathLength(self, coordinates: List[List[int]], k: int) -> int:
        xk, yk = coordinates[k]

        def lis(points):
            points.sort(key=lambda p: (p[0], -p[1]))
            tails = []
            for _, y in points:
                i = bisect_left(tails, y)
                if i == len(tails):
                    tails.append(y)
                else:
                    tails[i] = y
            return len(tails)

        before = [[x, y] for x, y in coordinates if x < xk and y < yk]
        after = [[x, y] for x, y in coordinates if x > xk and y > yk]
        return lis(before) + lis(after) + 1
