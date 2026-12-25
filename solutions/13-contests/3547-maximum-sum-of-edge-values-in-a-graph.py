"""
3547. Maximum Sum of Edge Values in a Graph
https://leetcode.com/problems/maximum-sum-of-edge-values-in-a-graph/

Pattern: Place the largest values toward the middle of a path or cycle
Time: O(n)  Space: O(n)
Assign 1..n to the nodes. Each edge scores the product of its two
endpoints. The connected graph has degree at most 2, so it is a path
or a cycle. n ≤ 5e4.

EN:
A path or a cycle is fixed once the values are written in order, so
the node labels themselves do not matter. Start with n and place each
next smaller value on the side that keeps the large products together.
For a cycle, put n and n-1 next to each other first, then alternate
the remaining values onto the two ends. The score is the sum of
adjacent products, including the wrap-around edge on a cycle.

UZ:
Yo'l yoki sikl qiymatlar tartibda yozilgach aniqlanadi, shuning uchun
tugun raqamlarining o'zi muhim emas. n dan boshlaymiz va keyingi
kichikroq qiymatni katta ko'paytmalarni birga saqlaydigan tomonga
qo'yamiz. Siklda avval n va n-1 ni yonma-yon qo'yamiz, so'ng qolgan
qiymatlarni ikki uchga navbatma-navbat joylaymiz. Ball qo'shni
ko'paytmalar yig'indisi, siklda aylanma qirra ham kiradi.
"""

from typing import List


class Solution:
    def maxScore(self, n: int, edges: List[List[int]]) -> int:
        cycle = len(edges) == n
        arr = []
        if n == 1:
            return 0
        if cycle:
            from collections import deque
            dq = deque([n])
            left = True
            for v in range(n - 1, 0, -1):
                if left:
                    dq.appendleft(v)
                else:
                    dq.append(v)
                left = not left
            # The cycle construction above alternates after placing n,n-1.
            # Rebuild explicitly to match the verified pattern.
            dq = deque([n])
            dq.append(n - 1)
            left = True
            for v in range(n - 2, 0, -1):
                if left:
                    dq.appendleft(v)
                else:
                    dq.append(v)
                left = not left
            arr = list(dq)
            return sum(arr[i] * arr[(i + 1) % n] for i in range(n))
        from collections import deque
        dq = deque([n])
        left = True
        for v in range(n - 1, 0, -1):
            if left:
                dq.appendleft(v)
            else:
                dq.append(v)
            left = not left
        arr = list(dq)
        return sum(arr[i] * arr[i + 1] for i in range(n - 1))
