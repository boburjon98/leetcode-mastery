"""
3600. Maximize Spanning Tree Stability with Upgrades
https://leetcode.com/problems/maximize-spanning-tree-stability-with-upgrades/

Pattern: Binary search stability, then Kruskal with upgrades
Time: O((n + m) log S)  Space: O(n)
Must-edges stay in the tree and cannot be upgraded.
Each optional edge may be doubled at most once, and at
most k upgrades are allowed. Stability is the weakest
edge of the tree. Return the maximum stability, or -1 if
no spanning tree exists. n, m ≤ 1e5, strength ≤ 1e5.

EN:
Must-edges have to form a forest; a cycle among them
makes every tree impossible. The best stability is
monotone, so binary search the target. For a target,
every must-edge needs strength at least the target,
because those edges cannot be upgraded. Join them first.
Then join optional edges that already meet the target
without an upgrade. Remaining gaps are closed with
optional edges whose doubled strength reaches the target,
and each such join spends one upgrade. The target works
when the graph becomes connected within k upgrades. The
highest successful target is the answer.

UZ:
Majburiy qirralar o'rmon hosil qilishi kerak; ular
orasidagi sikl har qanday daraxtni imkonsiz qiladi. Eng
yaxshi barqarorlik monoton, shuning uchun maqsadni ikkilik
qidiruv bilan topamiz. Berilgan maqsadda har bir majburiy
qirraning kuchi kamida shu maqsad bo'lishi kerak, chunki
ularni yangilab bo'lmaydi. Avval ularni ulaymiz. Keyin
yangilamasdan maqsadga yetadigan ixtiyoriy qirralarni
ulaymiz. Qolgan bo'shliqlarni ikkilangan kuchi maqsadga
yetadigan ixtiyoriy qirralar yopadi va har bir bunday
ulanish bitta yangilash sarflaydi. Graf k ta yangilash
ichida bog'lansa, maqsad ishlaydi. Muvaffaqiyatli eng
yuqori maqsad javobdir.
"""

from typing import List


class Solution:
    def maxStability(self, n: int, edges: List[List[int]], k: int) -> int:
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def reset():
            for i in range(n):
                parent[i] = i

        for u, v, _, must in edges:
            if must:
                ru, rv = find(u), find(v)
                if ru == rv:
                    return -1
                parent[ru] = rv

        def can(target: int) -> bool:
            reset()
            for u, v, s, must in edges:
                if must:
                    if s < target:
                        return False
                    parent[find(u)] = find(v)
            for u, v, s, must in edges:
                if not must and s >= target:
                    ru, rv = find(u), find(v)
                    if ru != rv:
                        parent[ru] = rv
            upgrades = 0
            for u, v, s, must in edges:
                if not must and s < target <= 2 * s:
                    ru, rv = find(u), find(v)
                    if ru != rv:
                        parent[ru] = rv
                        upgrades += 1
                        if upgrades > k:
                            return False
            root = find(0)
            return all(find(i) == root for i in range(n))

        lo, hi, ans = 1, 200000, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if can(mid):
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans
