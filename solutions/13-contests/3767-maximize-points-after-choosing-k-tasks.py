"""
3767. Maximize Points After Choosing K Tasks
https://leetcode.com/problems/maximize-points-after-choosing-k-tasks/

Pattern: Take the better technique, then switch the cheapest extras
Time: O(n log n)  Space: O(n)
Each task scores technique1[i] or technique2[i]. At least k
tasks must use technique 1. Return the maximum total score.
n ≤ 1e5, k ≤ n.

EN:
First assign every task to the higher-scoring technique and
count how many already use technique 1. If that count is at
least k, the total is optimal. Otherwise switch the remaining
tasks that currently prefer technique 2, starting with the
smallest score loss, until k technique-1 tasks are chosen.

UZ:
Avval har bir vazifani yuqoriroq ball beradigan usulga
biriktirib, allaqachon 1-usulni tanlaganlar sonini sanaymiz.
Bu son kamida k bo'lsa, jami optimal. Aks holda hozir
2-usulni afzal ko'radigan qolgan vazifalarni, ball yo'qotishi
eng kichigidan boshlab, k ta 1-usul vazifasi tanlanguncha
almashtiramiz.
"""

from typing import List


class Solution:
    def maxPoints(self, technique1: List[int], technique2: List[int], k: int) -> int:
        total = 0
        forced = 0
        costs = []
        for a, b in zip(technique1, technique2):
            if a >= b:
                total += a
                forced += 1
            else:
                total += b
                costs.append(b - a)
        need = k - forced
        if need <= 0:
            return total
        costs.sort()
        return total - sum(costs[:need])
