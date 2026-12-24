"""
3327. Check if DFS Strings Are Palindromes
https://leetcode.com/problems/check-if-dfs-strings-are-palindromes/

Pattern: Postorder segments plus forward and reverse hashes
Time: O(n)  Space: O(n)
For each node, the DFS string visits children in index order
and then appends the node. Return whether each such string is
a palindrome. n ≤ 1e5.

EN:
The DFS string of a subtree is the postorder of that subtree,
and postorder places every subtree in one contiguous segment.
Build the children lists, then produce the postorder string and
record the segment of every node. Hash the string forward and
backward. A segment is a palindrome when its forward hash equals
the backward hash of the mirrored segment. Answer each node from
those two hashes.

UZ:
Qism daraxtning DFS satri shu qism daraxtning postorder i, va
postorder har bir qism daraxtni bitta uzluksiz bo'lakka joylaydi.
Bolalar ro'yxatini quramiz, keyin postorder satrini hosil qilib
har bir tugunning bo'lagini yozamiz. Satrni oldinga va orqaga
xeshlaymiz. Bo'lak palindrom bo'lishi uning oldinga xeshi aks
bo'lakning orqaga xeshiga teng bo'lishi bilan bir xil. Har bir
tugunga shu ikki xeshdan javob beramiz.
"""

from typing import List


class Solution:
    def findAnswer(self, parent: List[int], s: str) -> List[bool]:
        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)

        order = []
        start = [0] * n
        end = [0] * n

        def dfs(u: int) -> None:
            start[u] = len(order)
            for v in children[u]:
                dfs(v)
            order.append(s[u])
            end[u] = len(order)

        dfs(0)
        text = "".join(order)
        mod1 = 1_000_000_007
        mod2 = 1_000_000_009
        base = 911382323

        def build(src: str):
            h1 = [0] * (n + 1)
            h2 = [0] * (n + 1)
            p1 = [1] * (n + 1)
            p2 = [1] * (n + 1)
            for i, ch in enumerate(src):
                val = ord(ch)
                h1[i + 1] = (h1[i] * base + val) % mod1
                h2[i + 1] = (h2[i] * base + val) % mod2
                p1[i + 1] = p1[i] * base % mod1
                p2[i + 1] = p2[i] * base % mod2
            return h1, h2, p1, p2

        f1, f2, p1, p2 = build(text)
        rev = text[::-1]
        r1, r2, _, _ = build(rev)

        def piece(h, p, mod, l, r):
            return (h[r] - h[l] * p[r - l]) % mod

        ans = []
        for i in range(n):
            l, r = start[i], end[i]
            # mirrored segment in the reversed string
            rl, rr = n - r, n - l
            same = (
                piece(f1, p1, mod1, l, r) == piece(r1, p1, mod1, rl, rr)
                and piece(f2, p2, mod2, l, r) == piece(r2, p2, mod2, rl, rr)
            )
            ans.append(same)
        return ans
