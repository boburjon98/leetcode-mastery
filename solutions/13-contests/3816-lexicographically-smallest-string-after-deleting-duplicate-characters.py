"""
3816. Lexicographically Smallest String After Deleting Duplicate Characters
https://leetcode.com/problems/lexicographically-smallest-string-after-deleting-duplicate-characters/

Pattern: Greedy subsequence with last-occurrence guards
Time: O(n · 26²)  Space: O(n · 26)
Delete any occurrence of a letter that still appears twice. Keep at least
one copy of every distinct letter. n ≤ 1e5.

EN:
Only deletions are allowed, so the answer is a subsequence. Every letter
that appears in s must survive at least once, because a unique letter can
never be deleted. Extra copies are useful only when a small letter can be
kept again without skipping the last chance of a letter that is still
missing. Precompute the last index of each letter and, for every start
index, the next index of each letter. Repeatedly take the smallest letter
whose earliest remaining occurrence still leaves every other still-needed
letter somewhere to the right. Append it, mark that letter as already
kept, and continue after that index until every distinct letter has been
kept. Stop as soon as the required set is empty: any further character
would only lengthen a finished prefix.

UZ:
Faqat o'chirish mumkin, shuning uchun javob qismketma-ketlik. s dagi har
harf kamida bir marta qolishi kerak, chunki yagona harf o'chirilmaydi.
Qo'shimcha nusxa faqat kichik harfni yana saqlash hali yetishmayotgan
harfning oxirgi imkonini o'tkazib yubormasa foydali. Har harfning oxirgi
indeksini va har boshlanishdan keyingi birinchi indeksini oldindan
hisoblaymiz. Har qadamda eng kichik harfni olamiz: uning eng erta qolgan
o'rni hali kerak bo'lgan boshqa harflarni o'ngda qoldirsin. Uni yozamiz,
shu harfni saqlangan deb belgilaymiz va barcha turli harflar saqlanguncha
davom etamiz. Kerakli to'plam bo'shashi bilan to'xtaymiz, chunki keyingi
belgi tayyor prefiksni faqat uzaytiradi.
"""


class Solution:
    def lexSmallestAfterDeletion(self, s: str) -> str:
        n = len(s)
        last = [-1] * 26
        for i, ch in enumerate(s):
            last[ord(ch) - 97] = i
        first_from = [[n] * 26 for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            row = first_from[i + 1][:]
            row[ord(s[i]) - 97] = i
            first_from[i] = row
        need = 0
        for ch in set(s):
            need |= 1 << (ord(ch) - 97)
        i = 0
        ans = []
        while need:
            chosen = -1
            chosen_j = -1
            for c in range(26):
                j = first_from[i][c]
                if j >= n:
                    continue
                ok = True
                bit = 1
                for x in range(26):
                    if need & bit and x != c and last[x] <= j:
                        ok = False
                        break
                    bit <<= 1
                if ok:
                    chosen = c
                    chosen_j = j
                    break
            ans.append(chr(97 + chosen))
            need &= ~(1 << chosen)
            i = chosen_j + 1
        return "".join(ans)
