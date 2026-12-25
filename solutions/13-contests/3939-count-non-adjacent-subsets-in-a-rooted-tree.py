"""
3939. Count Non Adjacent Subsets in a Rooted Tree
https://leetcode.com/problems/count-non-adjacent-subsets-in-a-rooted-tree/

Pattern: Tree DP over subset-sum residues
Time: O(n · k²)  Space: O(n · k)
Count non-empty node subsets whose values sum to a multiple of k and
that contain no parent-child pair. n ≤ 1000, k ≤ 100.

EN:
Process the tree from the leaves upward. For each node keep two arrays:
ways in its subtree when the node itself is excluded, and ways when the
node is included. A node starts excluded with the empty choice, or
included with its own value. Merging a child is independent. If the
node is excluded, the child may be either excluded or included. If the
node is included, the child must be excluded. After the root is done,
add the residue-0 ways of both states and subtract the empty subset.

UZ:
Daraxtni barglardan yuqoriga qayta ishlaymiz. Har tugun uchun ikki
massiv saqlanadi: tugunning o'zi chiqarilgandagi yo'llar va tugun
kiritilgandagi yo'llar. Tugun bo'sh tanlov bilan chiqarilgan, yoki
o'z qiymati bilan kiritilgan holda boshlanadi. Bolani birlashtirish
mustaqil. Tugun chiqarilgan bo'lsa, bola chiqarilishi yoki
kiritilishi mumkin. Tugun kiritilgan bo'lsa, bola chiqarilishi shart.
Ildiz tugagach, ikkala holatning 0 qoldiqli yo'llarini qo'shamiz va
bo'sh to'plamni ayiramiz.
"""


class Solution:
    def countValidSubsets(self, parent: list[int], nums: list[int], k: int) -> int:
        MOD = 10**9 + 7
        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)

        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            stack.extend(children[u])
        order.reverse()

        exc = [None] * n
        inc = [None] * n
        for u in order:
            e = [0] * k
            e[0] = 1
            ainc = [0] * k
            ainc[nums[u] % k] = 1
            for v in children[u]:
                both = [(exc[v][r] + inc[v][r]) % MOD for r in range(k)]
                ne = [0] * k
                ni = [0] * k
                for a in range(k):
                    ea = e[a]
                    ia = ainc[a]
                    if ea:
                        for b in range(k):
                            bb = both[b]
                            if bb:
                                ne[(a + b) % k] = (ne[(a + b) % k] + ea * bb) % MOD
                    if ia:
                        cv = exc[v]
                        for b in range(k):
                            cb = cv[b]
                            if cb:
                                ni[(a + b) % k] = (ni[(a + b) % k] + ia * cb) % MOD
                e, ainc = ne, ni
            exc[u] = e
            inc[u] = ainc
        return (exc[0][0] + inc[0][0] - 1) % MOD
