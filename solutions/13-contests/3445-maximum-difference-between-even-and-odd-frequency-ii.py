"""
3445. Maximum Difference Between Even and Odd Frequency II
https://leetcode.com/problems/maximum-difference-between-even-and-odd-frequency-ii/

Pattern: Prefix frequencies with parity buckets and prefix minima
Time: O(n)  Space: O(n)
Maximize freq[a] - freq[b] in a substring of length at least k,
where a occurs an odd number of times and b occurs a positive
even number of times. s uses only digits 0-4 and n ≤ 3e4.

EN:
Build prefix counts for each digit. For every ordered pair of
distinct digits a and b, scan the string by the right end.
Every left index that leaves a substring of length at least k
is stored in one of four buckets, keyed by the parity of the
two prefix counts, together with a running minimum of
pref[a] - pref[b] at those left indices. For the current right
end, the needed parities make a odd and b even. A pointer then
keeps only those stored left indices whose b-count is strictly
smaller than the count at the right end, so b is nonzero. The
best difference is the current prefix difference minus the
smallest stored difference among those valid left indices.

UZ:
Har bir raqam uchun prefiks sanog'ini quramiz. a va b har xil
raqamlarning har bir tartibli juftligi uchun satrni o'ng chekka
bo'yicha skanerlaymiz. Uzunligi kamida k bo'lgan qism satr
qoldiradigan har bir chap indeks ikki prefiks sanog'ining
juft-toqligiga qarab to'rt chelakdan biriga yoziladi va shu
chap indekslardagi pref[a] - pref[b] ning joriy minimumi
saqlanadi. Joriy o'ng chekka uchun kerakli juftliklar a ni toq,
b ni juft qiladi. Keyin ko'rsatkich faqat b sanog'i o'ng
chekkadagi sanoqdan qat'iy kichik bo'lgan chap indekslarni
qoldiradi, shunda b noldan farq qiladi. Eng yaxshi farq joriy
prefiks farqidan shu yaroqli chap indekslardagi eng kichik
saqlangan farqni ayirishdir.
"""


class Solution:
    def maxDifference(self, s: str, k: int) -> int:
        n = len(s)
        chars = "01234"
        pref = {c: [0] * (n + 1) for c in chars}
        for i, ch in enumerate(s):
            for c in chars:
                pref[c][i + 1] = pref[c][i] + (1 if ch == c else 0)

        ans = -10**9
        for a in chars:
            for b in chars:
                if a == b:
                    continue
                pa, pb = pref[a], pref[b]
                # lists of (pref_b, diff) appended by increasing left; prefix minima of diff
                buckets = [[[], []] for _ in range(2)]  # [parity_a][parity_b] -> list
                pmins = [[[], []] for _ in range(2)]
                ptr = [[0, 0], [0, 0]]
                best = [[10**9, 10**9], [10**9, 10**9]]
                added = -1
                for end in range(1, n + 1):
                    left_lim = end - k
                    while added < left_lim:
                        added += 1
                        pda = pa[added] & 1
                        pdb = pb[added] & 1
                        diff = pa[added] - pb[added]
                        buckets[pda][pdb].append(pb[added])
                        prev = pmins[pda][pdb][-1] if pmins[pda][pdb] else 10**9
                        pmins[pda][pdb].append(diff if diff < prev else prev)
                    if left_lim < 0:
                        continue
                    need_a = (pa[end] & 1) ^ 1
                    need_b = pb[end] & 1
                    # advance pointer for this parity while pref_b < pb[end]
                    lst = buckets[need_a][need_b]
                    p = ptr[need_a][need_b]
                    while p < len(lst) and lst[p] < pb[end]:
                        p += 1
                    ptr[need_a][need_b] = p
                    if p == 0:
                        continue
                    ans = max(ans, (pa[end] - pb[end]) - pmins[need_a][need_b][p - 1])
        return ans
