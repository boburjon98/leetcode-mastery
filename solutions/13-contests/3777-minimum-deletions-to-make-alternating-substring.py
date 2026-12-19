"""
3777. Minimum Deletions to Make Alternating Substring
https://leetcode.com/problems/minimum-deletions-to-make-alternating-substring/

Pattern: Fenwick tree over adjacent-equal flags
Time: O((n + q) log n)  Space: O(n)
Flips mutate s. A range query asks how many deletions make s[l..r]
alternating. n, q ≤ 1e5.

EN:
An alternating substring forbids equal neighbors. In a binary string the
fewest deletions for s[l..r] equal the number of indices i in (l, r]
with s[i] == s[i - 1]: keep one character from each equal run and delete
the rest. Mark those flags as 1 in a Fenwick tree. A type-2 query sums
the flags on [l + 1, r]. A flip at j only changes whether j still matches
j - 1 and whether j + 1 still matches j, so two point updates keep the
tree current. Length 1 ranges return 0.

UZ:
Navbatma-navbat qator qo'shni teng belgilarni taqiqlaydi. Ikkilik qatorda
s[l..r] uchun eng kam o'chirishlar s[i] == s[i - 1] bo'lgan (l, r]
indekslar soniga teng: har teng blokdan bittasini qoldirib qolganini
o'chiramiz. Bu belgilarni Fenwick daraxtida 1 qilib saqlaymiz. 2-tur
so'rov [l + 1, r] yig'indisini qaytaradi. j dagi flip faqat j ning j - 1
bilan va j + 1 ning j bilan mosligini o'zgartiradi, shuning uchun ikkita
nuqta yangilanishi yetadi. Uzunligi 1 oralik 0 qaytaradi.
"""

from typing import List


class Fenwick:
    def __init__(self, n: int):
        self.n = n
        self.bit = [0] * (n + 1)

    def add(self, i: int, v: int) -> None:
        i += 1
        while i <= self.n:
            self.bit[i] += v
            i += i & -i

    def query(self, i: int) -> int:
        if i < 0:
            return 0
        i += 1
        s = 0
        while i > 0:
            s += self.bit[i]
            i -= i & -i
        return s


class Solution:
    def minDeletions(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        chars = list(s)
        bad = [0] * n
        bit = Fenwick(n)
        for i in range(1, n):
            if chars[i] == chars[i - 1]:
                bad[i] = 1
                bit.add(i, 1)

        ans: List[int] = []
        for q in queries:
            if q[0] == 1:
                j = q[1]
                chars[j] = "B" if chars[j] == "A" else "A"
                if j > 0:
                    nxt = int(chars[j] == chars[j - 1])
                    if nxt != bad[j]:
                        bit.add(j, nxt - bad[j])
                        bad[j] = nxt
                if j + 1 < n:
                    nxt = int(chars[j + 1] == chars[j])
                    if nxt != bad[j + 1]:
                        bit.add(j + 1, nxt - bad[j + 1])
                        bad[j + 1] = nxt
            else:
                _, l, r = q
                ans.append(bit.query(r) - bit.query(l))
        return ans
