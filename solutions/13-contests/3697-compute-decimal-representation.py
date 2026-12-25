"""
3697. Compute Decimal Representation
https://leetcode.com/problems/compute-decimal-representation/

Pattern: Nonzero decimal digits as place values
Time: O(log n)  Space: O(log n)
Write n as the fewest base-10 components, each a digit from 1 to 9
times a power of 10, in descending order. n ≤ 1e9.

EN:
Each decimal place contributes at most one component, and a zero
digit contributes nothing. Walk n from the ones place upward. When
the current digit is nonzero, record that digit times the current
place value. Reverse the collected parts so the largest place
comes first. That list is the shortest representation, because
combining two different places never yields a single base-10
component.

UZ:
Har o'nlik razryad ko'pi bilan bitta komponent beradi va nol
raqam hech narsa bermaydi. n ni birlar razryadidan yuqoriga
yuramiz. Joriy raqam nol bo'lmasa, shu raqamni joriy razryad
qiymatiga ko'paytirib yozamiz. Yig'ilgan qismlarni eng katta
razryad birinchi bo'lishi uchun teskari qilamiz. Bu ro'yxat eng
qisqa ifoda, chunki ikki xil razryadni birlashtirish bitta
o'nlik komponent bermaydi.
"""


class Solution:
    def decimalRepresentation(self, n: int) -> list[int]:
        parts = []
        place = 1
        while n:
            digit = n % 10
            if digit:
                parts.append(digit * place)
            n //= 10
            place *= 10
        parts.reverse()
        return parts
