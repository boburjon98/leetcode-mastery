"""
3848. Check Digitorial Permutation
https://leetcode.com/problems/check-digitorial-permutation/

Pattern: Digit factorial sum and sorted digits
Time: O(d log d)  Space: O(d)
A digitorial number equals the sum of the factorials of its digits.
Return whether some permutation of n, with no leading zero, is
digitorial. n ≤ 1e9, so there are at most 10 digits.

EN:
The factorial sum depends only on the digit multiset, not on order.
Compute that sum from the digits of n. Any permutation of n that
equals the sum must use exactly the same digits, so sort the decimal
digits of the sum and of n and compare them. A writing that starts
with zero is not the decimal form of that sum, so the sorted check
already rejects it when the digit counts differ.

UZ:
Faktoriallar yig'indisi faqat raqamlar to'plamiga bog'liq, tartibga
emas. Shu yig'indini n ning raqamlaridan hisoblaymiz. n ning
yig'indiga teng bo'lgan har qanday o'rin almashtirishi aynan bir xil
raqamlarni ishlatishi kerak, shuning uchun yig'indi va n ning o'nlik
raqamlarini saralab solishtiramiz. Nol bilan boshlanadigan yozuv shu
yig'indining o'nlik shakli emas, shuning uchun raqamlar soni farq
qilsa, saralangan tekshiruv uni allaqachon rad etadi.
"""


class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        fact = [1] * 10
        for i in range(1, 10):
            fact[i] = fact[i - 1] * i
        digits = list(map(int, str(n)))
        s = sum(fact[d] for d in digits)
        return sorted(str(s)) == sorted(str(n))
