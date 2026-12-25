"""
4148. Total Character Score
https://leetcode.com/problems/total-character-score/

Pattern: Count scored occurrences up to each character limit
Time: O(|word| + |chars|)  Space: O(|chars|)
The first limits[i] occurrences of chars[i] in word each score 1.
Later occurrences and characters missing from chars score 0.

EN:
Map each character in chars to its limit. Scan word from left to
right. Characters that are not in the map add nothing. For every
other character, count how many times it has appeared. Add 1 while
that count is still within the character's limit.

UZ:
chars dagi har bir belgini uning limitiga moslaymiz. word ni
chapdan o'ngga ko'rib chiqamiz. Xaritada yo'q belgilar hech narsa
qo'shmaydi. Qolgan har bir belgi uchun u necha marta uchraganini
sanaymiz. Bu sanoq belgining limitidan oshmaguncha 1 qo'shamiz.
"""


class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        lim = {c: limits[i] for i, c in enumerate(chars)}
        seen = {}
        score = 0
        for ch in word:
            if ch not in lim:
                continue
            seen[ch] = seen.get(ch, 0) + 1
            if seen[ch] <= lim[ch]:
                score += 1
        return score
