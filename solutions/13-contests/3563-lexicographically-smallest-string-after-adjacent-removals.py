"""
3563. Lexicographically Smallest String After Adjacent Removals
https://leetcode.com/problems/lexicographically-smallest-string-after-adjacent-removals/

Pattern: Interval DP for removable spans, then suffix choice
Time: O(n^3)  Space: O(n^2)
Adjacent letters that are consecutive in the circular alphabet may
be deleted. Return the lexicographically smallest string reachable
by any sequence of deletions. n ≤ 250.

EN:
Two letters are removable when their alphabet distance is 1 or 25,
so a and z count as consecutive. A span can disappear only when its
first letter pairs with some later letter, the letters between that
pair can disappear, and the suffix after the pair can disappear.
Those even-length spans are marked from short to long. Then, from
the right, each suffix keeps its first letter plus the best rest, or
drops a removable prefix and takes the best string after that pair,
whichever result is lexicographically smaller.

UZ:
Ikki harf alifbo masofasi 1 yoki 25 bo'lsa olib tashlanadi, shuning
uchun a va z ham ketma-ket hisoblanadi. Oraliq faqat birinchi harf
keyingi biror harf bilan juftlashsa, juft orasidagi harflar yo'qolsa
va juftdan keyingi qism ham yo'qolsa, butunlay o'chishi mumkin.
Juft uzunlikdagi bunday oraliqlar qisqadan uzunga belgilanadi.
Keyin o'ngdan har bir suffiks birinchi harf va eng yaxshi qolgan
qismni saqlaydi, yoki olib tashlanadigan prefiksni tashlab, juftdan
keyingi eng yaxshi satrni oladi — qaysi natija leksikografik
kichikroq bo'lsa.
"""

class Solution:
    def lexicographicallySmallestString(self, s: str) -> str:
        n = len(s)
        a = [ord(c) for c in s]

        def consecutive(x: int, y: int) -> bool:
            d = x - y
            if d < 0:
                d = -d
            return d == 1 or d == 25

        can = [[False] * n for _ in range(n)]
        for length in range(2, n + 1, 2):
            for i in range(0, n - length + 1):
                j = i + length - 1
                for k in range(i + 1, j + 1, 2):
                    if not consecutive(a[i], a[k]):
                        continue
                    if k > i + 1 and not can[i + 1][k - 1]:
                        continue
                    if k < j and not can[k + 1][j]:
                        continue
                    can[i][j] = True
                    break

        # best[i] = lexicographically smallest string obtainable from s[i:]
        best = [""] * (n + 1)
        for i in range(n - 1, -1, -1):
            cand = s[i] + best[i + 1]
            for k in range(i + 1, n, 2):
                if k > i + 1 and not can[i + 1][k - 1]:
                    continue
                if consecutive(a[i], a[k]) and best[k + 1] < cand:
                    cand = best[k + 1]
                    if cand == "":
                        break
            best[i] = cand
        return best[0]
