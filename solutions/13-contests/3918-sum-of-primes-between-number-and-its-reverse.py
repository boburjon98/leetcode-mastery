"""
3918. Sum of Primes Between Number and Its Reverse
https://leetcode.com/problems/sum-of-primes-between-number-and-its-reverse/

Pattern: Sieve the closed range between n and its digit reverse
Time: O(hi log log hi)  Space: O(hi)
r is n with its digits reversed. Sum every prime in
[min(n, r), max(n, r)]. 1 ≤ n ≤ 1000.

EN:
Reverse the decimal digits of n and take the closed interval
between n and that reverse. Mark composites with the sieve of
Eratosthenes up to the larger endpoint, treating 0 and 1 as
non-prime. Add every remaining prime inside the interval.

UZ:
n ning o'nlik raqamlarini teskarisiga aylantiramiz va n bilan
shu teskari son orasidagi yopiq oraliqni olamiz. Kattaroq
uchgacha Eratosfen g'alviri bilan murakkab sonlarni belgilaymiz,
0 va 1 tub emas. Oraliqdagi har bir tub sonni qo'shamiz.
"""


class Solution:
    def sumOfPrimesInRange(self, n: int) -> int:
        r = int(str(n)[::-1])
        lo, hi = min(n, r), max(n, r)
        prime = [True] * (hi + 1)
        if hi >= 0:
            prime[0] = False
        if hi >= 1:
            prime[1] = False
        p = 2
        while p * p <= hi:
            if prime[p]:
                for x in range(p * p, hi + 1, p):
                    prime[x] = False
            p += 1
        return sum(x for x in range(lo, hi + 1) if prime[x])
