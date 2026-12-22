"""
3474. Lexicographically Smallest Generated String
https://leetcode.com/problems/lexicographically-smallest-generated-string/

Pattern: Force T windows, then greedy smallest safe letter
Time: O((n + m) * n)  Space: O(n m)
Build the lex-smallest word of length n+m-1 whose length-m
windows match str2 exactly when str1 says T and differ when
str1 says F, or "" if impossible. n ≤ 1e4, m ≤ 500.

EN:
Place every T window first and reject conflicting overlaps.
For each F window, precompute whether a suffix is already
fixed and equal to str2. Fill the remaining positions from
left to right with the smallest letter that does not finish
an F window as an exact copy of str2. A letter is unsafe when
the prefix of that F window already matches, the letter keeps
the match, and the suffix after this position is forced to
match as well. If a fixed letter is unsafe, or no letter is
safe, no generated string exists.

UZ:
Avval har bir T oynasini joylab, ziddiyatli ustma-ustlikni
rad etamiz. Har bir F oynasi uchun suffiks allaqachon
mahkamlangan va str2 ga tengligini oldindan hisoblaymiz.
Qolgan pozitsiyalarni chapdan o'ngga, F oynasini str2 ning
aniq nusxasiga aylantirmaydigan eng kichik harf bilan
to'ldiramiz. Agar shu F oynasining prefiksi allaqachon mos
kelsa, harf moslikni davom ettirsa va undan keyingi suffiks
ham majburan mos kelsa, harf xavflidir. Mahkam harf xavfli
bo'lsa yoki xavfsiz harf topilmasa, generatsiya mumkin emas.
"""


class Solution:
    def generateString(self, str1: str, str2: str) -> str:
        n, m = len(str1), len(str2)
        L = n + m - 1
        word = ["?"] * L
        fixed = [False] * L
        for i, c in enumerate(str1):
            if c != "T":
                continue
            for j in range(m):
                pos = i + j
                if fixed[pos] and word[pos] != str2[j]:
                    return ""
                word[pos] = str2[j]
                fixed[pos] = True

        # forced_suffix[i][k] : positions i+k+1 .. i+m-1 are fixed and match str2
        # store only for F windows; index by start
        forced = [None] * n
        for i, c in enumerate(str1):
            if c != "F":
                continue
            arr = [False] * (m + 1)
            arr[m] = True
            ok = True
            for k in range(m - 1, -1, -1):
                p = i + k
                if not (fixed[p] and word[p] == str2[k]):
                    ok = False
                arr[k] = ok and arr[k + 1] if k < m else True
            # arr[k] means positions i+k .. end all fixed and match; we need suffix AFTER pos
            forced[i] = arr

        prefix_ok = [True] * n  # positions before current, for active F windows

        for pos in range(L):
            starts = range(max(0, pos - m + 1), min(n - 1, pos) + 1)

            def bad(ch: str) -> bool:
                for i in starts:
                    if str1[i] != "F":
                        continue
                    k = pos - i
                    if prefix_ok[i] and ch == str2[k] and forced[i][k + 1]:
                        return True
                return False

            if fixed[pos]:
                if bad(word[pos]):
                    return ""
            else:
                chosen = None
                for code in range(ord("a"), ord("z") + 1):
                    ch = chr(code)
                    if not bad(ch):
                        chosen = ch
                        break
                if chosen is None:
                    return ""
                word[pos] = chosen

            for i in starts:
                if str1[i] != "F":
                    continue
                k = pos - i
                if prefix_ok[i] and word[pos] != str2[k]:
                    prefix_ok[i] = False

        return "".join(word)
