"""
3260. Find the Largest Palindrome Divisible by K
https://leetcode.com/problems/find-the-largest-palindrome-divisible-by-k/

Pattern: Greedy first half with remainder feasibility
Time: O(n k)  Space: O(n k)
Return the largest n-digit palindrome divisible by k, as a
string with no leading zero. n ≤ 1e5, k ≤ 9.

EN:
The first half of a palindrome fixes the second half. Powers
of ten modulo k give the remainder contributed by placing a
digit and its mirror. From the right end of the half, the
reachable remainders of every suffix are recorded. The digits
are then filled from the left, always taking the largest digit
that still leaves a reachable remainder of zero for the rest.

UZ:
Palindromning birinchi yarmi ikkinchi yarmini belgilaydi.
O'nning k bo'yicha darajalari raqam va uning ko'zgusini
qo'yishdan hosil bo'ladigan qoldiqni beradi. Yarimning o'ng
chetidan har bir suffiksning yetib boriladigan qoldiqlari
yoziladi. Keyin raqamlar chapdan to'ldiriladi va har doim
qolgan qism uchun nol qoldiqni hali yetib boriladigan
qoldiradigan eng katta raqam olinadi.
"""


class Solution:
    def largestPalindrome(self, n: int, k: int) -> str:
        half = (n + 1) // 2
        pow10 = [1] * n
        for i in range(1, n):
            pow10[i] = (pow10[i - 1] * 10) % k

        def place_mod(pos: int, digit: int) -> int:
            add = digit * pow10[n - 1 - pos] % k
            mirror = n - 1 - pos
            if mirror != pos:
                add = (add + digit * pow10[n - 1 - mirror]) % k
            return add

        possible = [[False] * k for _ in range(half + 1)]
        possible[half][0] = True
        for pos in range(half - 1, -1, -1):
            start = 1 if pos == 0 else 0
            for r in range(k):
                if not possible[pos + 1][r]:
                    continue
                for d in range(start, 10):
                    possible[pos][(place_mod(pos, d) + r) % k] = True
        digits = ["0"] * n
        rem = 0
        for pos in range(half):
            start = 1 if pos == 0 else 0
            chosen = 0
            for d in range(9, start - 1, -1):
                contrib = place_mod(pos, d)
                need = (-rem - contrib) % k
                if possible[pos + 1][need]:
                    chosen = d
                    break
            digits[pos] = str(chosen)
            digits[n - 1 - pos] = str(chosen)
            rem = (rem + place_mod(pos, chosen)) % k
        return "".join(digits)
