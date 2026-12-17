"""
4000. Largest Integer With Given Digit Sum
https://leetcode.com/problems/largest-integer-with-given-digit-sum/

Pattern: Greedy
Time: O(n)  Space: O(n)
At most n digits, digit sum = s; maximize the integer.

EN:
    Impossible if s > 9n (except s=0 → 0). Fill MSB→LSB with as many 9s
    as possible while leaving enough capacity in remaining digits:
    put = min(9, rem), raised if rem − put would exceed 9·rest.

UZ:
s > 9n bo'lsa imkonsiz (s=0 → 0). MSB→LSB da qolgan raqamlarga
sig'adigan darajada katta raqam: put = min(9, rem), kerak bo'lsa
rem − put ≤ 9·rest sharti bilan oshiramiz.
"""


class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        if s == 0:
            return 0
        if s > 9 * n:
            return -1
        digits = [0] * n
        rem = s
        for i in range(n):
            rest = n - i - 1
            put = min(9, rem)
            if rem - put > 9 * rest:
                put = rem - 9 * rest
            digits[i] = put
            rem -= put
        return int("".join(map(str, digits)))
