"""
3435. Frequencies of Shortest Supersequences
https://leetcode.com/problems/frequencies-of-shortest-supersequences/

Pattern: Enumerate duplicate letters and check a precedence DAG
Time: O(2^k * (k + w))  Space: O(k + w)
All words have length 2 and use at most 16 letters. Return the
letter-frequency arrays of every shortest common supersequence,
keeping one array per distinct frequency pattern. w ≤ 256.

EN:
A letter that appears as a doubled word must occur twice; every
other used letter occurs once or twice. For a candidate set of
frequencies, model each occurrence as a node and require the
first copy of a letter to precede its second copy. Each word
needs its first letter's earliest copy to appear before its
second letter's latest copy. If those precedence edges form a
cycle, no supersequence has those frequencies. Enumerate which
optional letters are doubled, keep the assignments with the
fewest extra copies, and emit the corresponding 26-length
frequency arrays.

UZ:
Ikki marta yozilgan so'zda uchraydigan harf ikki marta kelishi
shart; qolgan ishlatilgan harf bir yoki ikki marta keladi.
Nomzod chastotalar uchun har bir nusxani tugun qilamiz va
harfning birinchi nusxasi ikkinchisidan oldin kelishini
talab qilamiz. Har bir so'z birinchi harfining eng erta
nusxasi ikkinchi harfining eng kech nusxasidan oldin kelishini
talab qiladi. Bu ustunlik qirralari sikl hosil qilsa, bunday
chastotali superketma-ketlik yo'q. Ixtiyoriy harflarning qaysi
birlari ikkilanishini sanab, eng kam qo'shimcha nusxali
variantlarni saqlaymiz va mos 26 uzunlikdagi chastota
massivlarini qaytaramiz.
"""

from typing import List


class Solution:
    def supersequences(self, words: List[str]) -> List[List[int]]:
        letters = sorted({ch for w in words for ch in w})
        idx = {ch: i for i, ch in enumerate(letters)}
        k = len(letters)
        forced = [False] * k
        edges = []
        for w in words:
            a, b = idx[w[0]], idx[w[1]]
            edges.append((a, b))
            if a == b:
                forced[a] = True

        optional = [i for i in range(k) if not forced[i]]
        m = len(optional)
        best = 10**9
        answers = []

        def is_dag(freq):
            # nodes: for freq 1 one node; for freq 2 first and last
            node_first = [-1] * k
            node_last = [-1] * k
            n_nodes = 0
            for c in range(k):
                if freq[c] == 1:
                    node_first[c] = node_last[c] = n_nodes
                    n_nodes += 1
                else:
                    node_first[c] = n_nodes
                    node_last[c] = n_nodes + 1
                    n_nodes += 2
            graph = [[] for _ in range(n_nodes)]
            indeg = [0] * n_nodes

            def add(u, v):
                if u == v:
                    return False
                graph[u].append(v)
                indeg[v] += 1
                return True

            for c in range(k):
                if freq[c] == 2 and not add(node_first[c], node_last[c]):
                    return False
            for a, b in edges:
                if not add(node_first[a], node_last[b]):
                    return False
            stack = [i for i in range(n_nodes) if indeg[i] == 0]
            seen = 0
            while stack:
                u = stack.pop()
                seen += 1
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        stack.append(v)
            return seen == n_nodes

        for mask in range(1 << m):
            freq = [2 if forced[i] else 1 for i in range(k)]
            extra = 0
            for j in range(m):
                if mask & (1 << j):
                    freq[optional[j]] = 2
                    extra += 1
            if extra > best:
                continue
            if not is_dag(freq):
                continue
            out = [0] * 26
            for i, ch in enumerate(letters):
                out[ord(ch) - 97] = freq[i]
            if extra < best:
                best = extra
                answers = [out]
            else:
                answers.append(out)
        return answers
