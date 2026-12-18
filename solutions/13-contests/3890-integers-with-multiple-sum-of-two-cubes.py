"""
3890. Integers With Multiple Sum of Two Cubes
https://leetcode.com/problems/integers-with-multiple-sum-of-two-cubes/

Pattern: Enumerate cube-sum pairs
Time: O(n^{2/3})  Space: O(n^{2/3})
Collect every x ≤ n that is a^3 + b^3 for at least two pairs with
1 ≤ a ≤ b. n ≤ 1e9, so the cube root is at most 1000.

EN:
Walk a from 1 while 2a^3 is at most n, and for each a walk b from a
upward. Add a^3 + b^3 to a counter until the sum passes n. A sum is
good when the counter reaches at least 2, meaning two different pairs
produced it. Return those sums in ascending order.

UZ:
2a^3 n dan oshmaguncha a ni 1 dan yuramiz va har a uchun b ni a dan
yuqoriga yuramiz. Yig'indi n dan o'tguncha a^3 + b^3 ni hisoblagichga
qo'shamiz. Hisoblagich kamida 2 ga yetganda yig'indi yaxshi, ya'ni
uni ikki xil juftlik hosil qilgan. Shu yig'indilarni o'sish tartibida
qaytaramiz.
"""

from collections import defaultdict


class Solution:
    def findGoodIntegers(self, n: int) -> list[int]:
        cnt = defaultdict(int)
        a = 1
        while a * a * a <= n:
            b = a
            while True:
                s = a * a * a + b * b * b
                if s > n:
                    break
                cnt[s] += 1
                b += 1
            a += 1
        return sorted(x for x, c in cnt.items() if c >= 2)
