"""
3591. Check if Any Element Has Prime Frequency
https://leetcode.com/problems/check-if-any-element-has-prime-frequency/

Pattern: Count frequencies, then test each count for primality
Time: O(n sqrt(n))  Space: O(n)
Return true when any value in nums appears a prime number of
times. n ≤ 100.

EN:
Count how often each value appears. A count is prime when it is
at least 2 and no integer from 2 through its square root divides
it. Return true if any frequency is prime.

UZ:
Har bir qiymat necha marta uchrashini sanaymiz. Sanoq kamida 2
bo'lsa va 2 dan uning kvadrat ildizigacha bo'lgan hech bir butun
son unga bo'linmasa, u tubdir. Biror chastota tub bo'lsa, true
qaytaramiz.
"""

from typing import List


class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        def is_prime(x: int) -> bool:
            if x < 2:
                return False
            d = 2
            while d * d <= x:
                if x % d == 0:
                    return False
                d += 1
            return True

        freq = {}
        for x in nums:
            freq[x] = freq.get(x, 0) + 1
        return any(is_prime(c) for c in freq.values())
