"""
3714. Longest Balanced Substring II
https://leetcode.com/problems/longest-balanced-substring-ii/

Pattern: Runs, two-letter prefix balance, and three-letter prefix keys
Time: O(n)  Space: O(n)
s uses only a, b, and c. Return the longest substring in which
every distinct character appears the same number of times.
n ≤ 1e5.

EN:
A run of one repeated character is always balanced, so scan the
runs and keep the longest. A balanced substring with exactly two
letters has equal counts of those letters and does not contain
the third. Split the string on the missing letter. Inside each
remaining segment, map the two letters to +1 and -1 and keep the
first index of every prefix balance; a repeated balance marks a
subsegment with equal counts. A balanced substring with all three
letters has equal counts of a, b, and c. Scan prefix counts and
store the first index of each pair (count_a - count_b,
count_a - count_c). When the same pair appears again, the
substring between those indices has equal counts of all three
letters. The answer is the longest length found in these cases.

UZ:
Bitta belgining takroridan iborat qator doimo muvozanatli,
shuning uchun qatorlarni ko'rib eng uzunini saqlaymiz. Aynan ikki
harfli muvozanatli qism satrda shu ikki harf teng marta uchraydi
va uchinchi harf bo'lmaydi. Satrni yetishmayotgan harf bo'yicha
ajratamiz. Har bir qolgan bo'lakda ikki harfni +1 va -1 ga
moslaymiz va har bir prefiks balansining birinchi indeksini
saqlaymiz; balansning takrorlanishi teng sanoqli bo'lakni
bildiradi. Uchala harfli muvozanatli qism satrda a, b va c
sanoqlari teng. Prefiks sanoqlarini yuritamiz va har bir
(count_a - count_b, count_a - count_c) juftligining birinchi
indeksini saqlaymiz. Xuddi shu juftlik yana paydo bo'lganda, shu
indekslar orasidagi qism satrda uchala harf teng marta uchraydi.
Javob shu hollarda topilgan eng katta uzunlikdir.
"""


class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        best = 1
        run = 1
        for i in range(1, n):
            if s[i] == s[i - 1]:
                run += 1
            else:
                best = max(best, run)
                run = 1
        best = max(best, run)

        for x, y in (("a", "b"), ("a", "c"), ("b", "c")):
            i = 0
            while i < n:
                if s[i] != x and s[i] != y:
                    i += 1
                    continue
                j = i
                while j < n and (s[j] == x or s[j] == y):
                    j += 1
                bal = 0
                first = {0: i - 1}
                for k in range(i, j):
                    bal += 1 if s[k] == x else -1
                    if bal in first:
                        best = max(best, k - first[bal])
                    else:
                        first[bal] = k
                i = j

        ca = cb = cc = 0
        first = {(0, 0): -1}
        for i, ch in enumerate(s):
            if ch == "a":
                ca += 1
            elif ch == "b":
                cb += 1
            else:
                cc += 1
            key = (ca - cb, ca - cc)
            if key in first:
                best = max(best, i - first[key])
            else:
                first[key] = i
        return best
