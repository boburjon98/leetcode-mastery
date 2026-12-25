"""
3602. Hexadecimal and Hexatrigesimal Conversion
https://leetcode.com/problems/hexadecimal-and-hexatrigesimal-conversion/

Pattern: Repeated division into a shared digit alphabet
Time: O(log n)  Space: O(log n)
Return the base-16 form of n squared concatenated with the
base-36 form of n cubed. n ≤ 1000.

EN:
Convert a positive integer by repeatedly taking the remainder
modulo the base and mapping that remainder onto the digit
alphabet 0-9 and A-Z. Reverse the collected digits. Apply
this conversion to n*n in base 16 and to n*n*n in base 36,
then concatenate the two strings.

UZ:
Musbat butun sonni asosga bo'lib qoldiqni olish va shu
qoldiqni 0-9 va A-Z raqam alifbosiga moslash orqali
o'giramiz. Yig'ilgan raqamlarni teskari qilamiz. Bu
o'girishni n*n uchun 16 asosda va n*n*n uchun 36 asosda
qo'llaymiz, so'ng ikki satrni birlashtiramiz.
"""


class Solution:
    def concatHex36(self, n: int) -> str:
        def conv(x, base):
            digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            if x == 0:
                return "0"
            out = []
            while x:
                out.append(digits[x % base])
                x //= base
            return "".join(reversed(out))
        return conv(n * n, 16) + conv(n * n * n, 36)
