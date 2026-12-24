"""
3823. Reverse Letters Then Special Characters in a String
https://leetcode.com/problems/reverse-letters-then-special-characters-in-a-string/

Pattern: Reverse each character class, then refill the same slots
Time: O(n)  Space: O(n)
Reverse the letters in letter positions, then reverse the
special characters in special positions. n ≤ 100.

EN:
Collect the letters in order and the special characters in
order. Reverse both lists. Walk the original string. Whenever
the original character is a letter, write the next reversed
letter. Otherwise write the next reversed special character.
The two reversals use disjoint positions, so the order of the
two passes does not change the result.

UZ:
Harflarni tartib bilan va maxsus belgilarni tartib bilan
yig'amiz. Ikkala ro'yxatni teskari qilamiz. Asl satrni yuramiz.
Asl belgi harf bo'lsa, keyingi teskari harfni yozamiz. Aks
holda keyingi teskari maxsus belgini yozamiz. Ikki teskari
qilish ajralgan o'rinlardan foydalanadi, shuning uchun ikki
o'tish tartibi natijani o'zgartirmaydi.
"""


class Solution:
    def reverseByType(self, s: str) -> str:
        letters = [ch for ch in s if ch.islower()]
        specials = [ch for ch in s if not ch.islower()]
        letters.reverse()
        specials.reverse()
        out = []
        li = si = 0
        for ch in s:
            if ch.islower():
                out.append(letters[li])
                li += 1
            else:
                out.append(specials[si])
                si += 1
        return ''.join(out)
