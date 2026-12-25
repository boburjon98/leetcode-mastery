"""
3790. Smallest All-Ones Multiple
https://leetcode.com/problems/smallest-all-ones-multiple/

Pattern: Build repunits modulo k until the remainder repeats
Time: O(k)  Space: O(k)
Return the length of the shortest number made only of digit 1
that is divisible by k, or -1. 2 ≤ k ≤ 1e5.

EN:
A number made only of ones cannot be divisible by 2 or by 5, so
return -1 in those cases. Otherwise build the remainder of 1,
11, 111, and so on by multiplying the previous remainder by 10
and adding 1. Return the length when the remainder becomes 0.
If a remainder repeats before that, the sequence cycles and no
such multiple exists.

UZ:
Faqat birlardan iborat son 2 ga yoki 5 ga bo'linmaydi, shuning
uchun bu hollarda -1 qaytaramiz. Aks holda 1, 11, 111 va
hokazo sonlarning qoldig'ini oldingi qoldiqni 10 ga ko'paytirib
1 qo'shish orqali quramiz. Qoldiq 0 bo'lganda uzunlikni
qaytaramiz. Undan oldin qoldiq takrorlansa, ketma-ketlik
aylanadi va bunday karrali son yo'q.
"""


class Solution:
    def minAllOneMultiple(self, k: int) -> int:
        if k % 2 == 0 or k % 5 == 0:
            return -1
        rem = 0
        seen = set()
        length = 0
        while True:
            rem = (rem * 10 + 1) % k
            length += 1
            if rem == 0:
                return length
            if rem in seen:
                return -1
            seen.add(rem)
