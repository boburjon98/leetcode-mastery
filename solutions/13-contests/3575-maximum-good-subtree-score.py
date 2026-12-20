"""
3575. Maximum Good Subtree Score
https://leetcode.com/problems/maximum-good-subtree-score/

Pattern: Subtree knapsack over 10-bit digit masks
Time: O(n * 1024^2)  Space: O(n * 1024)
A good subset uses every digit at most once across the chosen node
values. For each subtree, take the maximum good sum, then add those
maxima modulo 1e9+7. n ≤ 500.

EN:
Each node value is turned into a digit mask, or rejected when a digit
repeats inside the value. A postorder pass keeps, for every subtree,
the best sum for each mask of used digits. The subtree starts with
the empty selection, and the root is added when its own digits are
unique. Each child table is merged by combining masks that share no
digit and adding the two sums. The best value in the finished table
is that subtree's score, and the answer is the sum of all scores.

UZ:
Har bir tugun qiymati raqam maskasiga aylantiriladi, yoki qiymat
ichida raqam takrorlansa rad etiladi. Postorder yurish har bir qism
daraxt uchun ishlatilgan raqamlarning har bir maskasi bo'yicha eng
yaxshi yig'indini saqlaydi. Qism daraxt bo'sh tanlovdan boshlanadi
va ildizning o'z raqamlari noyob bo'lsa, ildiz qo'shiladi. Har bir
bola jadvali umumiy raqami bo'lmagan maskalarni birlashtirib, ikki
yig'indini qo'shish orqali qo'shiladi. Tayyor jadvaldagi eng yaxshi
qiymat shu qism daraxtning ballidir, javob esa barcha ballar
yig'indisidir.
"""

from typing import List


class Solution:
    def goodSubtreeSum(self, vals: List[int], par: List[int]) -> int:
        n = len(vals)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[par[i]].append(i)

        masks = [0] * n
        for i, x in enumerate(vals):
            m = 0
            ok = True
            while x:
                d = x % 10
                bit = 1 << d
                if m & bit:
                    ok = False
                    break
                m |= bit
                x //= 10
            masks[i] = m if ok else -1

        MOD = 10**9 + 7
        FULL = (1 << 10) - 1
        best = [0] * n
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            stack.extend(children[u])

        dps = [None] * n
        for u in reversed(order):
            dp = [-1] * 1024
            dp[0] = 0
            if masks[u] >= 0:
                dp[masks[u]] = vals[u]
            for v in children[u]:
                child = dps[v]
                ndp = [-1] * 1024
                for m1 in range(1024):
                    if dp[m1] < 0:
                        continue
                    if dp[m1] > ndp[m1]:
                        ndp[m1] = dp[m1]
                    for m2 in range(1024):
                        if child[m2] < 0 or (m1 & m2):
                            continue
                        cand = dp[m1] + child[m2]
                        nm = m1 | m2
                        if cand > ndp[nm]:
                            ndp[nm] = cand
                dp = ndp
            mx = 0
            for m in range(1024):
                if dp[m] > mx:
                    mx = dp[m]
            best[u] = mx
            dps[u] = dp
        return sum(best) % MOD
