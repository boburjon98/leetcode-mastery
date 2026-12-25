"""
3992. Rearrange String to Avoid Character Pair
https://leetcode.com/problems/rearrange-string-to-avoid-character-pair/

Pattern: Place every y, then the other letters, then every x
Time: O(n)  Space: O(n)
Rearrange s so every y appears before every x. Any valid
permutation is accepted. n ≤ 100.

EN:
Collect the y characters, the x characters, and everything
else into three lists, keeping their original order inside
each list. Concatenate y, then the other letters, then x.
Every y then appears before every x, and the result uses
exactly the characters of s.

UZ:
y belgilarini, x belgilarini va qolgan hamma narsani uchta
ro'yxatga yig'amiz va har bir ro'yxat ichida asl tartibni
saqlaymiz. Avval y, keyin boshqa harflar, keyin x ni
birlashtiramiz. Shunda har bir y har bir x dan oldin keladi
va natija s ning aynan shu belgilaridan iborat bo'ladi.
"""


class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        ys = []
        xs = []
        mid = []
        for ch in s:
            if ch == y:
                ys.append(ch)
            elif ch == x:
                xs.append(ch)
            else:
                mid.append(ch)
        return "".join(ys + mid + xs)
