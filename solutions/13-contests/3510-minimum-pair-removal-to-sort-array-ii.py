"""
3510. Minimum Pair Removal to Sort Array II
https://leetcode.com/problems/minimum-pair-removal-to-sort-array-ii/

Pattern: Always merge the minimum-sum adjacent pair with a heap
Time: O(n log n)  Space: O(n)
Repeatedly replace the leftmost adjacent pair with the minimum
sum by that sum, until the array is non-decreasing. Count the
operations. n ≤ 1e5.

EN:
If the array is already non-decreasing, the answer is 0. Keep
each value in a doubly linked list and push every adjacent pair
onto a min-heap by sum, then by left index. While any adjacent
decrease remains, pop pairs until the left index is still alive
and still points at the same right neighbor with the same sum.
Remove the three old neighbor comparisons from the decrease
count, write the sum into the left index, and unlink the right
index. Then add back any new decreases with the surviving
neighbors and push those two new pairs. Each successful merge
counts as one operation.

UZ:
Massiv allaqachon kamaymaydigan bo'lsa, javob 0. Har bir
qiymatni ikki tomonlama bog'langan ro'yxatda saqlaymiz va har
bir qo'shni juftlikni yig'indi, so'ng chap indeks bo'yicha
min-heapga qo'yamiz. Biror qo'shni kamayish qolguncha,
juftliklarni chap indeks hali tirik bo'lib, o'sha o'ng qo'shniga
va o'sha yig'indiga ishora qilguncha olamiz. Uchta eski qo'shni
taqqoslashni kamayish sanog'idan olib tashlaymiz, yig'indini
chap indeksga yozamiz va o'ng indeksni uzamiz. Keyin tirik
qo'shnilar bilan yangi kamayishlarni qayta qo'shamiz va shu
ikkita yangi juftlikni heapga qo'yamiz. Har bir muvaffaqiyatli
birlashtirish bitta amal hisoblanadi.
"""

import heapq
from typing import List


class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return 0
        val = nums[:]
        prev = [i - 1 for i in range(n)]
        nxt = [i + 1 for i in range(n)]
        nxt[-1] = -1
        alive = [True] * n
        bad = 0
        for i in range(n - 1):
            if val[i] > val[i + 1]:
                bad += 1
        if bad == 0:
            return 0
        heap = [(val[i] + val[i + 1], i) for i in range(n - 1)]
        heapq.heapify(heap)
        ops = 0
        while bad:
            s, i = heapq.heappop(heap)
            if not alive[i]:
                continue
            j = nxt[i]
            if j == -1 or not alive[j] or val[i] + val[j] != s:
                continue
            p = prev[i]
            k = nxt[j]
            if p != -1 and val[p] > val[i]:
                bad -= 1
            if val[i] > val[j]:
                bad -= 1
            if k != -1 and val[j] > val[k]:
                bad -= 1
            val[i] = s
            alive[j] = False
            nxt[i] = k
            if k != -1:
                prev[k] = i
            if p != -1 and val[p] > val[i]:
                bad += 1
            if k != -1 and val[i] > val[k]:
                bad += 1
            if p != -1:
                heapq.heappush(heap, (val[p] + val[i], p))
            if k != -1:
                heapq.heappush(heap, (val[i] + val[k], i))
            ops += 1
        return ops
