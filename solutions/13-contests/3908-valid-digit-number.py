"""
3908. Valid Digit Number
https://leetcode.com/problems/valid-digit-number/

Pattern: Digit string check
Time: O(log n)  Space: O(log n)
n is valid when its decimal form contains digit x and does not start
with x. 0 ≤ n ≤ 1e5, 0 ≤ x ≤ 9.

EN:
Convert n and x to decimal strings. The number is valid exactly when the
digit string of x appears somewhere in the digit string of n and the
first character of n is different from that digit. A leading zero never
appears because n is written without leading zeros, except for n = 0
itself, which starts with 0 and is therefore invalid when x is 0.

UZ:
n va x ni o'nlik satrlarga aylantiramiz. Son faqat x raqami n satrida
uchrasa va n ning birinchi belgisi shu raqamdan farq qilsa yaroqli.
Bosh nol yozilmaydi, faqat n = 0 ning o'zi 0 bilan boshlanadi va x = 0
bo'lganda yaroqsiz.
"""


class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        s = str(n)
        d = str(x)
        return d in s and s[0] != d
