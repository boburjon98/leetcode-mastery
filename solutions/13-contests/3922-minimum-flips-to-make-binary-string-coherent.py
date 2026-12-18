"""
3922. Minimum Flips to Make Binary String Coherent
https://leetcode.com/problems/minimum-flips-to-make-binary-string-coherent/

Pattern: Hamming distance to coherent shapes
Time: O(n)  Space: O(1)
A coherent binary string has neither "011" nor "110" as a subsequence.
Flip the fewest bits. n ≤ 1e5.

EN:
The subsequence "011" is a 0 followed later by two 1s, and "110" is two
1s followed later by a 0. A string with zero or one 1 is always coherent.
Two or more 1s are coherent only when the string is all 1s, or when it
is exactly 1, then any number of 0s, then 1. The minimum flips are
therefore the smallest of: flip every 1 to 0, flip every 0 to 1, keep a
single 1 and flip the other 1s, or force both ends to 1 and the middle
to 0. An all-zero string already costs 0, so the extra candidate of cost
1 does not change the answer.

UZ:
"011" qismketma-ketligi keyinroq ikkita 1 keladigan 0, "110" esa
keyinroq 0 keladigan ikkita 1. Nol yoki bitta 1 li satr doim coherent.
Ikkita yoki undan ko'p 1 faqat satr butunlay 1 bo'lsa, yoki aniq 1,
keyin nollar, keyin 1 bo'lsa coherent. Eng kam flip shularning eng
kichigi: barcha 1 ni 0 qilish, barcha 0 ni 1 qilish, bitta 1 ni
qoldirib qolgan 1 larni aylantirish, yoki ikkala chetni 1 va o'rtani 0
qilish. Butunlay nol satr allaqachon 0 turadi, shuning uchun 1 narxli
qo'shimcha nomzod javobni o'zgartirmaydi.
"""


class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        ones = s.count("1")
        best = min(ones, n - ones)
        if ones == 0:
            best = min(best, 1)
        else:
            best = min(best, ones - 1)
        if n >= 2:
            cost = (s[0] != "1") + (s[-1] != "1")
            cost += sum(ch != "0" for ch in s[1:-1])
            best = min(best, cost)
        return best
