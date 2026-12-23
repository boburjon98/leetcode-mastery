"""
3722. Lexicographically Smallest String After Reverse
https://leetcode.com/problems/lexicographically-smallest-string-after-reverse/

Pattern: Try every prefix reverse and every suffix reverse
Time: O(n^2)  Space: O(n)
Perform exactly one reverse of a prefix or a suffix and
return the lexicographically smallest string that appears.
n ≤ 1000.

EN:
Start from the original string. For every length k from 1
to n, reverse the first k characters and keep the rest,
then reverse the last k characters and keep the rest.
Compare each candidate with the best string seen so far
and keep the smaller one. Reversing a single character
leaves the string unchanged, so the original string is
always among the candidates.

UZ:
Asl satrdan boshlaymiz. 1 dan n gacha har bir k uzunlik
uchun birinchi k ta belgini teskarilaymiz va qolganini
saqlaymiz, keyin oxirgi k ta belgini teskarilaymiz va
qolganini saqlaymiz. Har bir nomzodni shu paytgacha
ko'rilgan eng kichik satr bilan solishtirib, kichigini
saqlaymiz. Bitta belgini teskarilash satrni o'zgartirmaydi,
shuning uchun asl satr doim nomzodlar orasida bo'ladi.
"""


class Solution:
    def lexSmallest(self, s: str) -> str:
        n = len(s)
        best = s
        for k in range(1, n + 1):
            cand = s[:k][::-1] + s[k:]
            if cand < best:
                best = cand
        for k in range(1, n + 1):
            cand = s[: n - k] + s[n - k :][::-1]
            if cand < best:
                best = cand
        return best
