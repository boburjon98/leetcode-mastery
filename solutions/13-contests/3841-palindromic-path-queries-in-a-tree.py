"""
3841. Palindromic Path Queries in a Tree
https://leetcode.com/problems/palindromic-path-queries-in-a-tree/

Pattern: Binary lifting LCA plus Fenwick XOR of root-path masks
Time: O((n + q) log n)  Space: O(n log n)
After point updates of node letters, answer whether the unique
path between two nodes can be rearranged into a palindrome.
n, q ≤ 5·10^4.

EN:
A string can be rearranged into a palindrome when at most one
letter has an odd count. Store each letter as one bit of a
26-bit mask, so the XOR of the masks on a path keeps exactly
the letters with odd counts. Root the tree and record an Euler
entry and exit for every node. A Fenwick tree stores those
masks, and the prefix XOR up to a node's entry is the mask of
the path from the root. Binary lifting finds the lowest common
ancestor. The path mask from u to v is the two root masks XOR
together, with the ancestor mask added back once. The path can
form a palindrome when that mask has at most one bit set. An
update XORs the old and new letter bits into the node's entry
and exit.

UZ:
Satrni palindromga qayta joylash uchun ko'pi bilan bitta
harfning soni toq bo'lishi kerak. Har bir harfni 26 bitli
maskaning bitta biti qilib saqlaymiz, shunda yo'ldagi maskalar
XOR i faqat soni toq harflarni qoldiradi. Daraxtni ildizlab,
har bir tugun uchun Eyler kirish va chiqishini yozamiz. Fenwick
daraxti shu maskalarni saqlaydi va tugun kirishigacha bo'lgan
prefiks XOR ildizdan kelgan yo'l maskasidir. Ikkilik ko'tarish
eng past umumiy ajdodni topadi. u dan v gacha yo'l maskasi ikki
ildiz maskasining XOR i bo'lib, ajdod maskasi bir marta qayta
qo'shiladi. Shu maskada ko'pi bilan bitta bit yoqilgan bo'lsa,
yo'l palindrom bo'la oladi. Yangilash eski va yangi harf
bitlarini tugunning kirish va chiqishiga XOR qiladi.
"""

from typing import List


class Solution:
    def palindromePath(
        self, n: int, edges: List[List[int]], s: str, queries: List[str]
    ) -> List[bool]:
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        log = max(1, n.bit_length())
        up = [[0] * n for _ in range(log)]
        depth = [0] * n
        parent = [-1] * n
        tin = [0] * n
        tout = [0] * n
        mask = [1 << (ord(ch) - 97) for ch in s]
        bit = [0] * (2 * n + 1)

        def add(i: int, val: int) -> None:
            i += 1
            while i <= 2 * n:
                bit[i] ^= val
                i += i & -i

        def pref(i: int) -> int:
            i += 1
            res = 0
            while i:
                res ^= bit[i]
                i -= i & -i
            return res

        timer = 0
        stack = [(0, -1, 0)]
        while stack:
            u, p, state = stack.pop()
            if state == 0:
                parent[u] = p
                tin[u] = timer
                add(timer, mask[u])
                timer += 1
                stack.append((u, p, 1))
                for v in g[u]:
                    if v != p:
                        depth[v] = depth[u] + 1
                        stack.append((v, u, 0))
            else:
                tout[u] = timer
                add(timer, mask[u])
                timer += 1

        for i in range(n):
            up[0][i] = 0 if parent[i] < 0 else parent[i]
        for k in range(1, log):
            prev = up[k - 1]
            cur = up[k]
            for i in range(n):
                cur[i] = prev[prev[i]]

        def lca(u: int, v: int) -> int:
            if depth[u] < depth[v]:
                u, v = v, u
            diff = depth[u] - depth[v]
            step = 0
            while diff:
                if diff & 1:
                    u = up[step][u]
                diff >>= 1
                step += 1
            if u == v:
                return u
            for k in range(log - 1, -1, -1):
                if up[k][u] != up[k][v]:
                    u = up[k][u]
                    v = up[k][v]
            return up[0][u]

        ans = []
        for q in queries:
            parts = q.split()
            if parts[0] == "update":
                u = int(parts[1])
                nxt = 1 << (ord(parts[2]) - 97)
                delta = mask[u] ^ nxt
                mask[u] = nxt
                add(tin[u], delta)
                add(tout[u], delta)
            else:
                u = int(parts[1])
                v = int(parts[2])
                a = lca(u, v)
                path = pref(tin[u]) ^ pref(tin[v]) ^ mask[a]
                ans.append(path.bit_count() <= 1)
        return ans
