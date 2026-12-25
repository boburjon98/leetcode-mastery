"""
3770. Largest Prime from Consecutive Prime Sum
https://leetcode.com/problems/largest-prime-from-consecutive-prime-sum/

Pattern: Sieve, then prefix of primes from 2
Time: O(n log log n)  Space: O(n)
Return the largest prime ≤ n that is a sum of consecutive
primes starting at 2, or 0 if none exists. n ≤ 5e5.

EN:
Sieve every prime up to n. Walk the primes in order from 2,
keeping a running sum. Stop once the sum exceeds n. Whenever
the current sum is itself prime, remember it. The last such
sum is the largest consecutive-prime-from-2 prime that fits.

UZ:
n gacha barcha tub sonlarni elakdan o'tkazamiz. Tub sonlarni
2 dan boshlab tartib bilan yurib, joriy yig'indini saqlaymiz.
Yig'indi n dan oshganda to'xtaymiz. Joriy yig'indi o'zi tub
bo'lsa, uni eslab qolamiz. Oxirgi shunday yig'indi sig'adigan
eng katta 2 dan boshlangan ketma-ket tub yig'indi tubidir.
"""


class Solution:
    def largestPrime(self, n: int) -> int:
        if n < 2:
            return 0
        sieve = [True] * (n + 1)
        sieve[0] = sieve[1] = False
        for i in range(2, int(n ** 0.5) + 1):
            if sieve[i]:
                step = i
                start = i * i
                sieve[start::step] = [False] * ((n - start) // step + 1)
        primes = [i for i in range(2, n + 1) if sieve[i]]
        s = 0
        best = 0
        for p in primes:
            s += p
            if s > n:
                break
            if sieve[s]:
                best = s
        return best
