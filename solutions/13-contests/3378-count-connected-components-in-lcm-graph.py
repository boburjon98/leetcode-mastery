"""
3378. Count Connected Components in LCM Graph
https://leetcode.com/problems/count-connected-components-in-lcm-graph/

Pattern: Union values that divide the same multiple up to threshold
Time: O(n + threshold log threshold)  Space: O(n + threshold)
Nodes hold unique values. An edge exists when lcm of the two
values is at most threshold. Return the number of components.
n ≤ 1e5, threshold ≤ 2e5.

EN:
A value larger than threshold cannot share an edge, because any
lcm is at least that value, so each such value is its own
component. Every other value is a union-find node. Two kept
values have lcm at most threshold exactly when both divide some
common multiple m ≤ threshold. For each kept value, walk its
multiples up to threshold and union that value with the first
kept divisor already recorded for the multiple. The number of
roots plus the oversized values is the component count.

UZ:
threshold dan katta qiymat qirra ola olmaydi, chunki har qanday
EKUK kamida shu qiymat, shuning uchun har biri alohida komponent.
Qolgan har bir qiymat union-find tuguni. Ikki saqlangan qiymatning
EKUK i threshold dan oshmasligi ularning ikkalasi ham threshold
dan oshmaydigan umumiy m karralisini bo'lishiga teng. Har bir
saqlangan qiymat uchun uning threshold gacha karralilarini
yuramiz va qiymatni shu karrali uchun allaqachon yozilgan birinchi
saqlangan bo'luvchi bilan birlashtiramiz. Ildizlar soni plus
katta qiymatlar komponentlar soni.
"""

from typing import List

class Solution:
    def countComponents(self, nums: List[int], threshold: int) -> int:
        parent = {}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        extra = 0
        present = []
        for v in nums:
            if v > threshold:
                extra += 1
            else:
                parent[v] = v
                present.append(v)
        rep = {}
        for d in present:
            multiple = d
            while multiple <= threshold:
                if multiple in rep:
                    union(d, rep[multiple])
                else:
                    rep[multiple] = d
                multiple += d
        roots = {find(v) for v in present}
        return len(roots) + extra
