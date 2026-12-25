"""
3483. Unique 3-Digit Even Numbers
https://leetcode.com/problems/unique-3-digit-even-numbers/

Pattern: Enumerate index triples and unique even values
Time: O(n^3)  Space: O(1)
Count distinct three-digit even numbers that can be built
from the given digits. Each array copy may be used once,
and a leading zero is not allowed. n ≤ 10.

EN:
Try every choice of hundreds digit whose index is unused
elsewhere and whose value is not zero. Then try every
unused index for the tens digit, and every unused index
for the units digit. Keep the formed number only when the
units digit is even. Insert each kept number into a set
so duplicate digit copies do not count twice. The answer
is the size of that set.

UZ:
Yuzlar xonasi uchun boshqa joyda ishlatilmagan va qiymati
nol bo'lmagan har bir indeksni sinab ko'ramiz. So'ng
o'nlar xonasi uchun ishlatilmagan har bir indeksni va
birlar xonasi uchun ishlatilmagan har bir indeksni
sinaymiz. Hosil bo'lgan sonni faqat birlar xonasi juft
bo'lganda saqlaymiz. Har bir saqlangan sonni to'plamga
qo'shamiz, shunda takroriy raqam nusxalari ikki marta
hisoblanmaydi. Javob shu to'plamning o'lchamidir.
"""

from typing import List


class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        seen = set()
        n = len(digits)
        for i in range(n):
            if digits[i] == 0:
                continue
            for j in range(n):
                if j == i:
                    continue
                for k in range(n):
                    if k == i or k == j or digits[k] % 2:
                        continue
                    seen.add(digits[i] * 100 + digits[j] * 10 + digits[k])
        return len(seen)
