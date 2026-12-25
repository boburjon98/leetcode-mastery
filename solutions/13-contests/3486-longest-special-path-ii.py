"""
3486. Longest Special Path II
https://leetcode.com/problems/longest-special-path-ii/

Pattern: Root-to-node path with one allowed duplicate value
Time: O(n log n)  Space: O(n)
A special path goes from an ancestor to a descendant. All node
values are distinct, except one value may appear twice. Return
the longest such path length and, among those paths, the fewest
nodes. n ≤ 5e4, edge length ≤ 1e3.

EN:
Walk the tree from the root and keep the current root-to-node
path. For each value, remember the path positions where it
appears. If a value appears three times, the path must start
after the earliest of those three positions. If two different
values are duplicated, the path must start after the earlier of
those duplicate witnesses, so only one duplicate remains. The
start index is the stricter of those two limits. The path length
is the distance from that start node to the current node. Track
the longest length, and use fewer nodes when lengths tie. Leaving
a node undoes its occurrence and restores the previous limits.

UZ:
Daraxtni ildizdan yurib, joriy ildizdan tugungacha yo'lni
saqlaymiz. Har bir qiymat uchun u yo'lda qaysi pozitsiyalarda
uchrashini eslab qolamiz. Qiymat uch marta uchrasa, yo'l shu
uchta pozitsiyaning eng birinchisidan keyin boshlanishi kerak.
Ikki xil qiymat takrorlansa, yo'l shu takror guvohlarining
oldingisidan keyin boshlanishi kerak, shunda faqat bitta takror
qoladi. Boshlanish indeksi shu ikki cheklovning qattiqrog'i.
Yo'l uzunligi shu boshlang'ich tugundan joriy tugungacha
masofa. Eng uzun uzunlikni saqlaymiz va uzunliklar teng bo'lsa
kamroq tugunni olamiz. Tugundan chiqish uning uchrashini bekor
qiladi va oldingi cheklovlarni tiklaydi.
"""

from typing import List


class Solution:
    def longestSpecialPath(self, edges: List[List[int]], nums: List[int]) -> List[int]:
        from sortedcontainers import SortedList

        n = len(nums)
        g = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, w))

        parent = [-1] * n
        dist = [0] * n
        children = [[] for _ in range(n)]
        seen = [False] * n
        seen[0] = True
        st = [0]
        while st:
            u = st.pop()
            for v, w in g[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    dist[v] = dist[u] + w
                    children[u].append(v)
                    st.append(v)

        occ = {}
        second = {}
        seconds = SortedList()
        path = []
        best_len = 0
        best_nodes = 1

        # (node, phase, saved_third_max); phase 0 = enter, 1 = leave
        dfs = [(0, 0, 0)]
        third_max = 0
        while dfs:
            u, phase, saved_third = dfs.pop()
            if phase == 1:
                val = nums[u]
                lst = occ[val]
                if len(lst) >= 2:
                    seconds.remove(second[val])
                    if len(lst) >= 3:
                        second[val] = lst[-3]
                        seconds.add(second[val])
                    else:
                        del second[val]
                lst.pop()
                if not lst:
                    del occ[val]
                path.pop()
                third_max = saved_third
                continue

            val = nums[u]
            saved = third_max
            path.append(u)
            idx = len(path) - 1
            lst = occ.setdefault(val, [])
            lst.append(idx)
            if len(lst) >= 3:
                third_max = max(third_max, lst[-3] + 1)
            if len(lst) >= 2:
                if val in second:
                    seconds.remove(second[val])
                second[val] = lst[-2]
                seconds.add(second[val])
            start = third_max
            if len(seconds) >= 2:
                start = max(start, seconds[-2] + 1)
            length = dist[u] - dist[path[start]]
            nodes = len(path) - start
            if length > best_len or (length == best_len and nodes < best_nodes):
                best_len = length
                best_nodes = nodes
            dfs.append((u, 1, saved))
            for v in children[u]:
                dfs.append((v, 0, 0))
        return [best_len, best_nodes]
