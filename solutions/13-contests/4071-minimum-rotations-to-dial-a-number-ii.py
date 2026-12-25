"""
4071. Minimum Rotations to Dial a Number II
https://leetcode.com/problems/minimum-rotations-to-dial-a-number-ii/

Pattern: Circular digit distance + one suffix reverse
Time: O(n)  Space: O(n)
Dial every digit with the fewest circular steps, optionally reversing
one suffix. n ≤ 1e5, so each candidate suffix must be scored in
constant extra work after one linear pass.

EN:
The dial is a circle of 10 digits, so the cost between two digits is
the shorter way around. First add the cost of dialing the original
string from pointer 0. Reversing a suffix does not change the internal
steps inside that suffix, because each step cost is symmetric. Only
the first step into the suffix changes: the pointer that entered the
suffix now goes to the old last digit instead of the old first digit
of the suffix. For a reverse of the whole string, that entry cost is
the move from 0 to the last digit. Try every suffix start and keep the
smallest total.

UZ:
Terish aylanasi 10 ta raqamdan iborat, shuning uchun ikki raqam
orasidagi narx qisqaroq yo'l. Avval ko'rsatkich 0 dan asl satrni
terish narxini qo'shamiz. Suffiksni teskari qilish shu suffiks
ichidagi qadamlarni o'zgartirmaydi, chunki har qadam narxi simmetrik.
Faqat suffiksga kirish qadami o'zgaradi: suffiksga kirgan ko'rsatkich
endi suffiksning eski birinchi raqami o'rniga eski oxirgi raqamiga
boradi. Butun satr teskari bo'lsa, bu kirish narxi 0 dan oxirgi
raqamga o'tish. Har suffiks boshlanishini sinab, eng kichik jami
narxni saqlaymiz.
"""


class Solution:
    def minRotations(self, n: int, s: str) -> int:
        def dist(a, b):
            d = abs(a - b)
            return d if d < 10 - d else 10 - d

        digits = [ord(c) - 48 for c in s]
        base = dist(0, digits[0])
        for i in range(n - 1):
            base += dist(digits[i], digits[i + 1])
        best = base
        # reverse whole string
        best = min(best, base - dist(0, digits[0]) + dist(0, digits[-1]))
        for k in range(1, n):
            cand = base - dist(digits[k - 1], digits[k]) + dist(digits[k - 1], digits[-1])
            if cand < best:
                best = cand
        return best
