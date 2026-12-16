"""
3953. Maximum Score with Co-Prime Element
https://leetcode.com/problems/maximum-score-with-co-prime-element/

Pattern: Linear sieve + Möbius / inclusion-exclusion
Time: O(n + R log R)  Space: O(R)
R = max(max(nums), maxVal) ≤ 1e5.

EN:
    Score = selectedValue − modificationCost, where the chosen index must be
    coprime to every other final value. For each candidate value i, Möbius
    inversion counts how many current nums are already coprime to i; the rest
    must be changed (cost c). If i already appears, keep one copy free
    (cost c−1, or 0 when i=1). If not, introduce i ≤ maxVal (cost max(c,1)).
    Maximize i − cost.

UZ:
Ball = selectedValue − modificationCost; tanlangan indeks boshqa barcha
qiymatlar bilan o'zaro tub bo'lishi kerak. Har bir nomzod i uchun Möbius
inversiyasi nums dagi nechtasi i bilan o'zaro tub ekanini sanaydi; qolganlari
o'zgarishi kerak (narx c). i allaqachon bo'lsa, bitta nusxa bepul
(narx c−1, i=1 da 0). Yo'q bo'lsa i ≤ maxVal ni kiritamiz (narx max(c,1)).
i − narx ni maksimallashtiramiz.
"""

from typing import List


class Solution:
    def maxScore(self, nums: List[int], maxVal: int) -> int:
        def linear_sieve_of_eratosthenes(n):
            primes = []
            spf = [-1] * (n + 1)
            for i in range(2, n + 1):
                if spf[i] == -1:
                    spf[i] = i
                    primes.append(i)
                for p in primes:
                    if i * p > n or p > spf[i]:
                        break
                    spf[i * p] = p
            return spf

        def mobius(spf):
            mu = [0] * len(spf)
            for i in range(1, len(mu)):
                mu[i] = (
                    1
                    if i == 1
                    else 0
                    if spf[i // spf[i]] == spf[i]
                    else -mu[i // spf[i]]
                )
            return mu

        mx = max(max(nums), maxVal)
        spf = linear_sieve_of_eratosthenes(mx)
        mu = mobius(spf)
        cnt = [0] * (mx + 1)
        for x in nums:
            cnt[x] += 1
        multiple_cnt = [0] * (mx + 1)
        for i in range(1, mx + 1):
            for j in range(i, mx + 1, i):
                multiple_cnt[i] += cnt[j]
        coprime_cnt = [0] * (mx + 1)
        for i in range(1, mx + 1):
            if not mu[i] * multiple_cnt[i]:
                continue
            for j in range(i, mx + 1, i):
                coprime_cnt[j] += mu[i] * multiple_cnt[i]
        result = 0
        for i in range(1, mx + 1):
            c = len(nums) - coprime_cnt[i]
            if cnt[i]:
                result = max(result, i - (c - 1 if i != 1 else 0))
            elif i <= maxVal:
                result = max(result, i - max(c, 1))
        return result
