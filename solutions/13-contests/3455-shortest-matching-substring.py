"""
3455. Shortest Matching Substring
https://leetcode.com/problems/shortest-matching-substring/

Pattern: KMP occurrences, then pair latest prefix with earliest suffix
Time: O(|s| + |p|)  Space: O(|s| + |p|)
p has exactly two '*', each matching any string. Return the
shortest substring of s that matches p, or -1 if none exists.
|s|, |p| ≤ 1e5.

EN:
Split p into the three literal pieces around the two stars.
Find every start of each piece with KMP; an empty piece can
start at every index, including the end. For each middle
occurrence, take the latest first piece that finishes before
the middle starts, and the earliest third piece that starts
after the middle ends. The span from that first start to the
end of that third piece is a candidate, and the shortest such
span is the answer. If any piece never occurs, return -1.

UZ:
p ni ikki yulduz atrofidagi uchta oddiy bo'lakka ajratamiz.
Har bir bo'lakning barcha boshlanishlarini KMP bilan topamiz;
bo'sh bo'lak har bir indeksda, jumladan oxirida ham
boshlanishi mumkin. Har bir o'rta uchrash uchun o'rta
boshlanishidan oldin tugaydigan eng oxirgi birinchi bo'lakni
va o'rta tugagandan keyin boshlanadigan eng erta uchinchi
bo'lakni olamiz. Shu birinchi boshlanishdan uchinchi bo'lak
oxirigacha bo'lgan oraliq nomzod, eng qisqasi javobdir. Biror
bo'lak umuman uchramasa, -1 qaytaramiz.
"""


class Solution:
    def shortestMatchingSubstring(self, s: str, p: str) -> int:
        import bisect

        parts = p.split("*")
        a, b, c = parts[0], parts[1], parts[2]
        n = len(s)

        def find_all(pat: str):
            if pat == "":
                return list(range(n + 1))
            m = len(pat)
            lps = [0] * m
            length = 0
            i = 1
            while i < m:
                if pat[i] == pat[length]:
                    length += 1
                    lps[i] = length
                    i += 1
                elif length:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
            res = []
            i = j = 0
            while i < n:
                if s[i] == pat[j]:
                    i += 1
                    j += 1
                    if j == m:
                        res.append(i - m)
                        j = lps[j - 1]
                elif j:
                    j = lps[j - 1]
                else:
                    i += 1
            return res

        occ_a = find_all(a)
        occ_b = find_all(b)
        occ_c = find_all(c)
        la, lb, lc = len(a), len(b), len(c)
        if not occ_a or not occ_b or not occ_c:
            return -1
        ans = -1
        for bpos in occ_b:
            ai = bisect.bisect_right(occ_a, bpos - la) - 1
            if ai < 0:
                continue
            ci = bisect.bisect_left(occ_c, bpos + lb)
            if ci >= len(occ_c):
                continue
            length = occ_c[ci] + lc - occ_a[ai]
            if ans < 0 or length < ans:
                ans = length
        return ans
