"""
3272. Find the Count of Good Integers
https://leetcode.com/problems/find-the-count-of-good-integers/

Pattern: Enumerate k-palindromes, then count digit rearrangements
Time: O(10^(n/2) * n)  Space: O(10^(n/2) * n)
Count n-digit integers whose digits can be rearranged into a
palindrome divisible by k. No leading zeros. n ≤ 10, k ≤ 9.

EN:
A good integer is fixed by the digit multiset of some
palindrome that is divisible by k. Every n-digit palindrome is
determined by its first half, including the middle digit when
n is odd, so those halves can be listed. If the palindrome is
divisible by k, its sorted digits identify the multiset. Each
unseen multiset contributes its distinct permutations, and
permutations that start with zero are removed.

UZ:
Yaxshi butun son k ga bo'linadigan biror palindromning raqam
to'plami bilan aniqlanadi. Har bir n xonali palindrom birinchi
yarmi bilan, n toq bo'lsa o'rta raqam bilan birga, belgilanadi,
shuning uchun shu yarimlarni sanab chiqish mumkin. Palindrom
k ga bo'linsa, saralangan raqamlari to'plamni bildiradi. Hali
ko'rilmagan har bir to'plam o'zining turli o'rin almashtirish-
larini qo'shadi, noldan boshlanadiganlari esa olib tashlanadi.
"""


from collections import Counter
from math import factorial


class Solution:
    def countGoodIntegers(self, n: int, k: int) -> int:
        half = (n + 1) // 2
        seen = set()
        start = 10 ** (half - 1)
        ans = 0
        for first in range(start, start * 10):
            left = str(first)
            if n % 2:
                pal = left + left[-2::-1]
            else:
                pal = left + left[::-1]
            if int(pal) % k:
                continue
            key = "".join(sorted(pal))
            if key in seen:
                continue
            seen.add(key)
            cnt = Counter(key)
            ways = factorial(n)
            for c in cnt.values():
                ways //= factorial(c)
            if cnt["0"]:
                lead = factorial(n - 1)
                rest = cnt.copy()
                rest["0"] -= 1
                for c in rest.values():
                    lead //= factorial(c)
                ways -= lead
            ans += ways
        return ans
