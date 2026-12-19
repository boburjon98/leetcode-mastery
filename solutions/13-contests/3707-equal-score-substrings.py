"""
3707. Equal Score Substrings
https://leetcode.com/problems/equal-score-substrings/

Pattern: Prefix score against half the total
Time: O(n)  Space: O(n)
Decide whether a string can be split into two non-empty parts with
equal alphabet scores, where a = 1 through z = 26. n ≤ 100.

EN:
Score every character by its alphabet position and add the scores.
If the total is odd, the two parts cannot match. Otherwise walk the
string and keep a prefix score, stopping before the last character so
both parts stay non-empty. The split works as soon as the prefix score
equals half the total.

UZ:
Har belgini alifbodagi o'rni bo'yicha baholaymiz va ballarni
qo'shamiz. Jami toq bo'lsa, ikki qism mos kelolmaydi. Aks holda
satrni yurib prefiks ballini saqlaymiz va ikkala qism bo'sh
qolmasligi uchun oxirgi belgidan oldin to'xtaymiz. Prefiks ball
jamining yarmiga teng bo'lishi bilan bo'linish ishlaydi.
"""


class Solution:
    def scoreBalance(self, s: str) -> bool:
        vals = [ord(c) - 96 for c in s]
        total = sum(vals)
        if total % 2:
            return False
        need = total // 2
        pref = 0
        for i in range(len(vals) - 1):
            pref += vals[i]
            if pref == need:
                return True
        return False
