"""
4079. Prime Subset Selection I
https://leetcode.com/problems/prime-subset-selection-i/

Pattern: Sieve + greedy smallest primes
Time: O(n log log n) sieve + O(π(n))  Space: O(n)
Max-size subset of primes ≤ n with sum ≤ s (any optimal OK).

EN:
    Smallest k primes have the minimal sum among size-k subsets, so the
    longest increasing prefix of primes ≤ n whose running sum ≤ s is optimal.
    Sieve up to n, then take primes while they fit the remaining budget.

UZ:
Eng kichik k ta tub — o'sha o'lchamdagi minimal yig'indi; shuning uchun
n gacha o'suvchi tublar prefiksi (yig'indi ≤ s) optimal. Sieve, keyin
qolgan byudjetga sig'adigan tublarini olamiz.
"""

from typing import List


class Solution:
    def maxPrimes(self, n: int, s: int) -> List[int]:
        if n < 2:
            return []
        sieve = [True] * (n + 1)
        sieve[0] = sieve[1] = False
        r = int(n**0.5)
        for i in range(2, r + 1):
            if sieve[i]:
                start = i * i
                sieve[start : n + 1 : i] = [False] * ((n - start) // i + 1)

        ans: List[int] = []
        for p in range(2, n + 1):
            if sieve[p]:
                if p <= s:
                    ans.append(p)
                    s -= p
                else:
                    break
        return ans
