"""
4112. Maximize Score After Zeroing Subtrees
https://leetcode.com/problems/maximize-score-after-zeroing-subtrees/

Pattern: Post-order tree DP, zero the weakest child when required or harmful
Time: O(n)  Space: O(n)
Each non-leaf must zero one child subtree if op is 1, or may
zero at most one if op is 0. Return the maximum remaining score
sum. n ≤ 1e5, scores may be negative.

EN:
Process the tree from the leaves upward. A leaf keeps its own
score. For every other node, first add the best scores of all
child subtrees. Then, if the node must zero a child, or if the
weakest child subtree has a negative best score, drop that
weakest child contribution. Zeroing a negative subtree raises
the total, and when a child must be chosen the cheapest one to
lose is the one with the smallest best score.

UZ:
Daraxtni barglardan yuqoriga qayta ishlaymiz. Barg o'z ballini
saqlaydi. Boshqa har bir tugun avval barcha bola qism daraxtlarining
eng yaxshi ballarini qo'shadi. Keyin, agar tugun bolani nolga
tushirishi shart bo'lsa, yoki eng zaif bola qism daraxtining
eng yaxshi balli manfiy bo'lsa, shu eng zaif bola hissasini
olib tashlaymiz. Manfiy qism daraxtni nolga tushirish yig'indini
oshiradi, bola tanlash shart bo'lganda esa yo'qotish eng arzon
bo'lgani eng kichik eng yaxshi ballga ega bo'lganidir.
"""


class Solution:
    def maxScore(self, parent: list[int], op: list[int], score: list[int]) -> int:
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

        best = [0] * n
        for u in reversed(order):
            if not children[u]:
                best[u] = score[u]
                continue
            total = score[u]
            smallest = None
            for v in children[u]:
                total += best[v]
                if smallest is None or best[v] < smallest:
                    smallest = best[v]
            if op[u] == 1 or smallest < 0:
                total -= smallest
            best[u] = total
        return best[0]
