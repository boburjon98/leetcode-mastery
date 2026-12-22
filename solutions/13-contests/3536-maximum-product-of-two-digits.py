"""
3536. Maximum Product of Two Digits
https://leetcode.com/problems/maximum-product-of-two-digits/

Pattern: Sort digits, multiply the two largest
Time: O(d log d)  Space: O(d)
Return the maximum product of any two digits of n. The same
digit may be used twice when it appears more than once.
10 ≤ n ≤ 1e9.

EN:
Split n into its decimal digits and sort them. The two largest
digits, which may be equal when that digit appears twice, give
the maximum product. Multiply those two digits.

UZ:
n ni o'nlik raqamlariga ajratib, ularni saralaymiz. Eng katta
ikkita raqam, agar shu raqam ikki marta uchrasa teng bo'lishi
mumkin, eng katta ko'paytmani beradi. Shu ikki raqamni
ko'paytiramiz.
"""


class Solution:
    def maxProduct(self, n: int) -> int:
        digits = sorted(int(c) for c in str(n))
        return digits[-1] * digits[-2]
