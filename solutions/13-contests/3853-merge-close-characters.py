"""
3853. Merge Close Characters
https://leetcode.com/problems/merge-close-characters/

Pattern: Repeatedly delete the preferred close duplicate
Time: O(n^3)  Space: O(n)
Equal characters merge when their indices differ by at most k. The
right character is removed. Among possible merges, the smallest left
index wins, then the smallest right index. n ≤ 100.

EN:
Keep the current string as a list of characters. Scan left indices
from the start, and for each left index scan right indices within
distance k. The first equal pair found is the required merge, because
the scan visits the smallest left index and then the smallest right
index. Delete that right character and scan again. Stop when a full
scan finds no close equal pair, then join the remaining characters.

UZ:
Joriy satrni belgilar ro'yxati sifatida saqlaymiz. Chap indekslarni
boshidan ko'ramiz va har bir chap indeks uchun k masofadagi o'ng
indekslarni ko'ramiz. Topilgan birinchi teng juftlik kerakli
birlashishdir, chunki ko'rish eng kichik chap indeksni, keyin eng
kichik o'ng indeksni uchratadi. Shu o'ng belgini o'chiramiz va
qayta ko'ramiz. To'liq ko'rish yaqin teng juftlik topmasa,
to'xtaymiz va qolgan belgilarni birlashtiramiz.
"""


class Solution:
    def mergeCharacters(self, s: str, k: int) -> str:
        chars = list(s)
        while True:
            best = None
            n = len(chars)
            for i in range(n):
                for j in range(i + 1, min(n, i + k + 1)):
                    if chars[i] == chars[j]:
                        best = (i, j)
                        break
                if best:
                    break
            if not best:
                break
            del chars[best[1]]
        return "".join(chars)
