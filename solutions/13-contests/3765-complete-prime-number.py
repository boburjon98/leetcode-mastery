"""
3765. Complete Prime Number
https://leetcode.com/problems/complete-prime-number/

Pattern: Check every decimal prefix and suffix for primality
Time: O(d^2 sqrt(num))  Space: O(d)
Return true when every prefix and every suffix of num is
prime. 1 ≤ num ≤ 1e9.

EN:
Convert num to its digit string. For every length from 1 to
the full length, test the leading prefix and the trailing
suffix with trial division. The first composite prefix or
suffix makes the answer false. If every one of those numbers
is prime, the number is complete.

UZ:
num ni raqamlar satriga aylantiramiz. 1 dan to'liq uzunlikkacha
har bir uzunlik uchun boshidagi prefiks va oxiridagi suffiksni
bo'linish sinovi bilan tekshiramiz. Birinchi murakkab prefiks
yoki suffiks javobni false qiladi. Shu sonlarning hammasi tub
bo'lsa, son to'liqdir.
"""


class Solution:
    def completePrime(self, num: int) -> bool:
        def is_prime(x: int) -> bool:
            if x < 2:
                return False
            if x % 2 == 0:
                return x == 2
            d = 3
            while d * d <= x:
                if x % d == 0:
                    return False
                d += 2
            return True

        s = str(num)
        for i in range(1, len(s) + 1):
            if not is_prime(int(s[:i])):
                return False
            if not is_prime(int(s[-i:])):
                return False
        return True
