"""
3470. Permutations IV
https://leetcode.com/problems/permutations-iv/

Pattern: Lexicographic digit DP with alternating parity counts
Time: O(n^2)  Space: O(n)
Return the k-th lexicographic alternating permutation of 1..n,
or [] if fewer than k exist. Adjacent values must differ in
parity. 1 ≤ n ≤ 100, 1 ≤ k ≤ 1e15.

EN:
An alternating permutation is fully determined by how the
remaining odds and evens are ordered once the next parity is
fixed, so the count is no! * ne! when the leftover sizes still
allow an alternating finish. Cap factorials so large k stays
safe. Build the answer left to right: try unused numbers in
increasing order, skip wrong parity after the first position,
and subtract the ways that start with a rejected candidate.
When the remaining k falls inside a candidate's block, place
it and flip the required parity.

UZ:
Muqobil permutatsiya, keyingi juftlik mahkamlangandan keyin
qolgan toq va juftlar tartibi bilan to'liq aniqlanadi, shuning
uchun agar qoldiq o'lchamlar muqobil yakunlashga ruxsat bersa,
soni no! * ne! bo'ladi. Katta k xavfsiz qolishi uchun faktorialni
cheklaymiz. Javobni chapdan o'ngga quramiz: ishlatilmagan
sonlarni o'sish tartibida sinab, birinchi pozitsiyadan keyin
noto'g'ri juftlikni tashlab, rad etilgan nomzod bilan
boshlanadigan usullarni ayiramiz. Qolgan k nomzod blokiga
tushsa, uni qo'yamiz va kerakli juftlikni aylantiramiz.
"""

from typing import List


class Solution:
    def permute(self, n: int, k: int) -> List[int]:
        INF = 10**18 + 7
        fact = [1] * (n + 1)
        for i in range(1, n + 1):
            v = fact[i - 1] * i
            fact[i] = v if v <= INF else INF

        def ways(no: int, ne: int, need_odd: bool) -> int:
            if need_odd:
                if no < ne or no > ne + 1:
                    return 0
            else:
                if ne < no or ne > no + 1:
                    return 0
            a = fact[no]
            b = fact[ne]
            if a >= INF or b >= INF or a > INF // b:
                return INF
            return a * b

        odds = list(range(1, n + 1, 2))
        evens = list(range(2, n + 1, 2))
        no, ne = len(odds), len(evens)

        # first position is free
        total = ways(no, ne, True) + ways(no, ne, False)
        if k > total:
            return []

        ans = []
        need_odd = None  # free for first
        used = set()
        rem_no, rem_ne = no, ne
        for _ in range(n):
            for x in range(1, n + 1):
                if x in used:
                    continue
                is_odd = x % 2 == 1
                if need_odd is True and not is_odd:
                    continue
                if need_odd is False and is_odd:
                    continue
                w = ways(
                    rem_no - (1 if is_odd else 0),
                    rem_ne - (0 if is_odd else 1),
                    not is_odd,
                )
                if k > w:
                    k -= w
                    continue
                ans.append(x)
                used.add(x)
                if is_odd:
                    rem_no -= 1
                else:
                    rem_ne -= 1
                need_odd = not is_odd
                break
        return ans
