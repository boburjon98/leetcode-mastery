"""
3775. Reverse Words With Same Vowel Count
https://leetcode.com/problems/reverse-words-with-same-vowel-count/

Pattern: Match later words to the first word's vowel count
Time: O(n)  Space: O(n)
Split s on spaces. Reverse every word after the first that has
the same vowel count as the first word. Vowels are aeiou.
n ≤ 1e5.

EN:
Count vowels in the first word and keep that target. For each
later word, count vowels the same way. When the count matches
the target, reverse that word in place inside the word list.
Join the words with single spaces at the end. The first word
never reverses.

UZ:
Birinchi so'zdagi unlilarni sanab, shu maqsadni saqlaymiz. Keyingi
har bir so'zda unlilarni xuddi shunday sanaymiz. Soni maqsadga
teng bo'lsa, so'zni so'zlar ro'yxatida joyida teskari qilamiz.
Oxirida so'zlarni bitta bo'shliq bilan birlashtiramiz. Birinchi
so'z hech qachon teskari bo'lmaydi.
"""


class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        vowels = set("aeiou")
        target = sum(ch in vowels for ch in words[0])
        for i in range(1, len(words)):
            if sum(ch in vowels for ch in words[i]) == target:
                words[i] = words[i][::-1]
        return " ".join(words)
