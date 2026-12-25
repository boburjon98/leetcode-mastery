"""
3519. Count Numbers with Non-Decreasing Digits
https://leetcode.com/problems/count-numbers-with-non-decreasing-digits/

Pattern: Base conversion plus a digit walk over non-decreasing numbers
Time: O(L^2 + n * b)  Space: O(n * b)
Count integers in [l, r] whose base-b digits are non-decreasing.
l and r have at most 100 decimal digits, and 2 ≤ b ≤ 10.
Return the count modulo 10^9+7.

EN:
Subtract the count of valid numbers up to l-1 from the count up
to r. Convert the decimal bound to base b. Zero is valid. Every
shorter positive length is counted by combinations: a
non-decreasing sequence of that length uses digits 1 through
b-1. For the bound's own length, walk the bound digits. At each
position, add every smaller legal digit and then any
non-decreasing suffix. After the walk, add the bound itself when
its digits are non-decreasing.

UZ:
r gacha bo'lgan yaroqli sonlar sonidan l-1 gacha bo'lganini
ayiramiz. O'nlik chegarani b asosiga o'tkazamiz. Nol yaroqli.
Har bir qisqaroq musbat uzunlik kombinatsiya bilan sanaladi:
shu uzunlikdagi kamaymaydigan ketma-ketlik 1 dan b-1 gacha
raqamlardan tuziladi. Chegaraning o'z uzunligi uchun chegara
raqamlarini yuramiz. Har bir pozitsiyada kichikroq yaroqli
raqamni va undan keyin kamaymaydigan qo'shimchani qo'shamiz.
Yurishdan keyin chegaraning raqamlari kamaymasa, chegaraning
o'zini ham qo'shamiz.
"""

from functools import lru_cache
from math import comb


class Solution:
    def countNumbers(self, l: str, r: str, b: int) -> int:
        mod = 10**9 + 7

        def dec_minus_one(s: str) -> str:
            if s == "0":
                return ""
            arr = list(s)
            i = len(arr) - 1
            while i >= 0 and arr[i] == "0":
                arr[i] = "9"
                i -= 1
            arr[i] = str(int(arr[i]) - 1)
            res = "".join(arr).lstrip("0")
            return res or "0"

        def to_base(s: str) -> list[int]:
            n = int(s)
            if n == 0:
                return [0]
            digits = []
            while n:
                digits.append(n % b)
                n //= b
            digits.reverse()
            return digits

        def count_len(length: int) -> int:
            # non-decreasing sequences of length `length` with digits 1..b-1
            return comb(length + b - 2, length)

        def count_leq(s: str) -> int:
            if s == "":
                return 0
            if s == "0":
                return 1
            digits = to_base(s)
            n = len(digits)
            ans = 1  # zero
            for length in range(1, n):
                ans += count_len(length)

            @lru_cache(None)
            def ways(rem: int, last: int) -> int:
                if rem == 0:
                    return 1
                total = 0
                for d in range(last, b):
                    total += ways(rem - 1, d)
                return total

            prev = 1
            for i, lim in enumerate(digits):
                for d in range(prev, lim):
                    ans += ways(n - i - 1, d)
                if lim < prev:
                    break
                prev = lim
            else:
                if digits[0] != 0 and all(digits[i] <= digits[i + 1] for i in range(n - 1)):
                    ans += 1
            return ans

        return (count_leq(r) - count_leq(dec_minus_one(l))) % mod
