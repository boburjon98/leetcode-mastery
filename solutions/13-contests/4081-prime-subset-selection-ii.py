"""
4081. Prime Subset Selection II
https://leetcode.com/problems/prime-subset-selection-ii/

Pattern: Sieve + 0/1 knapsack DP
Time: O(n + π(n)·s)  Space: O(s · L)
Max sum ≤ s of distinct primes ≤ n; then fewest primes; then lex-smallest.

EN:
    Sieve primes ≤ n. dp[j] = best subset summing to j (None if impossible).
    better prefers shorter length, then lex order. Process each prime once
    (backward knapsack). Return the best nonempty subset among max sums.

UZ:
n gacha tublarni sieve. dp[j] — yig'indisi j bo'lgan eng yaxshi to'plam.
better qisqaroq, keyin lex kichikni tanlaydi. Har tubni bir marta
(knapsack orqaga). Maks yig'indilar orasidan eng yaxshisini qaytaramiz.
"""

from typing import List, Optional


class Solution:
    def maxPrimeSubset(self, n: int, s: int) -> List[int]:
        is_prime = [True] * (n + 1)
        primes: List[int] = []
        for i in range(2, n + 1):
            if is_prime[i]:
                primes.append(i)
                for j in range(i * i, n + 1, i):
                    is_prime[j] = False

        def better(a: Optional[List[int]], b: Optional[List[int]]) -> Optional[List[int]]:
            if a is None:
                return b
            if b is None:
                return a
            if len(a) != len(b):
                return a if len(a) < len(b) else b
            return a if a < b else b

        dp: List[Optional[List[int]]] = [None] * (s + 1)
        dp[0] = []
        for p in primes:
            for j in range(s, p - 1, -1):
                if dp[j - p] is not None:
                    cand = dp[j - p] + [p]
                    dp[j] = better(dp[j], cand)

        best: Optional[List[int]] = None
        best_sum = -1
        for j in range(1, s + 1):
            if dp[j] is None:
                continue
            if j > best_sum:
                best_sum = j
                best = dp[j]
            elif j == best_sum:
                best = better(best, dp[j])
        return best if best is not None else []
