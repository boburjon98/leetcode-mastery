"""
3441. Minimum Cost Good Caption
https://leetcode.com/problems/minimum-cost-good-caption/

Pattern: Backward run-length DP, then lexicographic reconstruction
Time: O(26 n)  Space: O(26 n)
Change letters by alphabet steps so every run has length at
least 3, using minimum total cost. Among minimum-cost results,
return the lexicographically smallest string, or "" if
impossible. n ≤ 5e4.

EN:
If the caption is shorter than 3, no good caption exists.
Otherwise compute, from the end, the minimum cost to finish
the suffix when the run that ends just before the current
position has a given letter and a recorded length of 1, 2, or
at least 3. A run shorter than 3 must continue with the same
letter. A run of length at least 3 may continue, or switch to
the cheapest different starting letter. The first letter
always starts a run. After the minimum cost is known, rebuild
the answer from left to right by choosing the smallest letter
that can still finish with that minimum cost.

UZ:
Sarlavha 3 tadan qisqa bo'lsa, yaxshi sarlavha yo'q. Aks holda
oxiridan boshlab, joriy pozitsiyadan oldin tugagan yugurish
berilgan harf va 1, 2 yoki kamida 3 uzunlikka ega bo'lganda
qolgan qismni tugatishning eng kichik narxini hisoblaymiz.
Uzunligi 3 dan kichik yugurish shu harf bilan davom etishi
shart. Uzunligi kamida 3 bo'lgan yugurish davom etishi yoki
eng arzon boshqa boshlang'ich harfga o'tishi mumkin. Birinchi
harf doim yugurishni boshlaydi. Eng kichik narx ma'lum
bo'lgach, javobni chapdan o'ngga, shu minimal narx bilan
tugatish mumkin bo'lgan eng kichik harfni tanlab qayta
quramiz.
"""


class Solution:
    def minCostGoodCaption(self, caption: str) -> str:
        n = len(caption)
        if n < 3:
            return ""
        s = [ord(ch) - 97 for ch in caption]
        INF = 10**9
        # back[i][c][rl]: min cost to fill i..n-1 when the run ending at i-1
        # has char c and length rl (1, 2, or 3 meaning >=3). i == n is the end.
        back = [[[INF] * 4 for _ in range(26)] for _ in range(n + 1)]
        for c in range(26):
            back[n][c][3] = 0
        for i in range(n - 1, -1, -1):
            start = [0] * 26
            best = INF
            second = INF
            bestc = -1
            for c in range(26):
                val = abs(s[i] - c) + back[i + 1][c][1]
                start[c] = val
                if val < best:
                    second = best
                    best = val
                    bestc = c
                elif val < second:
                    second = val
            row = back[i]
            nxt = back[i + 1]
            si = s[i]
            for c in range(26):
                cont_cost = abs(si - c)
                row[c][1] = cont_cost + nxt[c][2]
                row[c][2] = cont_cost + nxt[c][3]
                switch = second if c == bestc else best
                cont = cont_cost + nxt[c][3]
                row[c][3] = cont if cont < switch else switch

        best0 = INF
        for c in range(26):
            val = abs(s[0] - c) + back[1][c][1]
            if val < best0:
                best0 = val
        if best0 >= INF:
            return ""

        res = []
        prev = -1
        rl = 0
        used = 0
        for i in range(n):
            chosen = -1
            for c in range(26):
                if i == 0:
                    ok = abs(s[0] - c) + back[1][c][1] == best0
                elif rl < 3:
                    if c != prev:
                        continue
                    ok = used + abs(s[i] - c) + back[i + 1][c][rl + 1] == best0
                elif c == prev:
                    ok = used + abs(s[i] - c) + back[i + 1][c][3] == best0
                else:
                    ok = used + abs(s[i] - c) + back[i + 1][c][1] == best0
                if ok:
                    chosen = c
                    break
            res.append(chr(chosen + 97))
            used += abs(s[i] - chosen)
            if i == 0 or chosen != prev:
                rl = 1
            else:
                rl = min(rl + 1, 3)
            prev = chosen
        return "".join(res)
