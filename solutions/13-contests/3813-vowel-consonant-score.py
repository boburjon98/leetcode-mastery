"""
3813. Vowel-Consonant Score
https://leetcode.com/problems/vowel-consonant-score/

Pattern: Single-pass letter counts
Time: O(n)  Space: O(1)
Score = floor(vowels / consonants); 0 if no consonants.

EN:
    Count only a–z letters: aeiou → vowels, else consonants. Spaces and
    digits are ignored. Return v // c when c > 0, else 0.

UZ:
Faqat a–z harflarni sanaymiz: aeiou — unli, qolganlari undosh. Bo'shliq
va raqamlar hisobga olinmaydi. c > 0 bo'lsa v // c, aks holda 0.
"""


class Solution:
    def vowelConsonantScore(self, s: str) -> int:
        vowels = set("aeiou")
        v = c = 0
        for ch in s:
            if "a" <= ch <= "z":
                if ch in vowels:
                    v += 1
                else:
                    c += 1
        return v // c if c else 0
