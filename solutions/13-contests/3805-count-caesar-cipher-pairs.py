"""
3805. Count Caesar Cipher Pairs
https://leetcode.com/problems/count-caesar-cipher-pairs/

Pattern: Canonical shift signature of each word
Time: O(n * m)  Space: O(n * m)
Two words are similar when a uniform Caesar shift turns one into
the other. Count index pairs i < j of similar words.
n * m ≤ 1e5.

EN:
A Caesar shift adds the same amount to every letter. Two words are
similar exactly when each letter differs from the first letter by
the same offsets. For each word, store those offsets modulo 26 as
a key. While scanning, the number of earlier words with the same
key is the number of new similar pairs. Add that count, then record
the current word.

UZ:
Sezar siljishi har bir harfga bir xil miqdor qo'shadi. Ikki so'z
o'xshash bo'ladi, faqat har bir harf birinchi harfdan bir xil
siljish bilan farq qilsa. Har bir so'z uchun shu siljishlarni
26 moduli bo'yicha kalit qilib saqlaymiz. Skanerlash paytida bir
xil kalitli oldingi so'zlar soni yangi o'xshash juftliklar
sonidir. Shu sonni qo'shamiz, keyin joriy so'zni yozamiz.
"""

from typing import List


class Solution:
    def countPairs(self, words: List[str]) -> int:
        cnt = {}
        ans = 0
        for w in words:
            base = ord(w[0])
            key = bytes((ord(c) - base) % 26 for c in w)
            ans += cnt.get(key, 0)
            cnt[key] = cnt.get(key, 0) + 1
        return ans
