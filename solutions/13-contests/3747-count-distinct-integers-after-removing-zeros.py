"""
3747. Count Distinct Integers After Removing Zeros
https://leetcode.com/problems/count-distinct-integers-after-removing-zeros/

Pattern: Count positive integers up to n whose digits are all nonzero
Time: O(log n)  Space: O(log n)
For every x from 1 to n, delete zero digits and count the
distinct integers obtained. n ≤ 1e15.

EN:
Deleting zeros from a number never produces a larger integer,
and every integer with no zero digit maps to itself. So the
distinct results are exactly the positive integers up to n
that contain no zero digit. Count all such integers with fewer
digits than n, then scan n from the left. At each position,
add the zero-free completions that use a smaller nonzero digit,
and stop if n itself has a zero. If every digit of n is
nonzero, count n as well.

UZ:
Noldan iborat raqamlarni o'chirish sonni kattalashtirmaydi va
noli yo'q har bir butun son o'ziga o'tadi. Shuning uchun turli
natijalar n dan katta bo'lmagan va raqamlarida nol bo'lmagan
musbat butun sonlardir. n dan kamroq xonali shunday sonlarni
sanaymiz, so'ng n ni chapdan ko'rib chiqamiz. Har bir
pozitsiyada kichikroq nolsiz raqam bilan tugaydigan
to'ldirishlarni qo'shamiz va n ning o'zida nol bo'lsa
to'xtaymiz. n ning barcha raqamlari nolsiz bo'lsa, n ni ham
hisoblaymiz.
"""


class Solution:
    def countDistinct(self, n: int) -> int:
        s = str(n)
        d = len(s)
        ans = 0
        p = 1
        for _ in range(1, d):
            p *= 9
            ans += p
        # numbers with the same length as n and no zero digits, <= n
        for i, ch in enumerate(s):
            digit = ord(ch) - 48
            rem = d - i - 1
            smaller = digit - 1 if digit > 0 else 0
            if i == 0:
                smaller = max(digit - 1, 0)
            else:
                smaller = digit - 1 if digit >= 1 else 0
            if smaller > 0:
                ans += smaller * (9 ** rem)
            if digit == 0:
                return ans
        ans += 1
        return ans
