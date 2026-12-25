"""
3913. Sort Vowels by Frequency
https://leetcode.com/problems/sort-vowels-by-frequency/

Pattern: Refill vowel slots by frequency, then first occurrence
Time: O(n)  Space: O(n)
Rearrange only the vowels of s so they appear from most frequent
to least frequent. Equal frequencies keep the order of first
occurrence. n ≤ 1e5.

EN:
Count each vowel and remember the index of its first appearance.
Sort the vowels by decreasing frequency, breaking ties by that
first index. Write the sorted vowels back into the vowel positions
from left to right, and leave every consonant where it is.

UZ:
Har bir unlini sanaymiz va uning birinchi uchragan indeksini
eslab qolamiz. Unlilarni chastota kamayishi bo'yicha, teng
chastotada esa shu birinchi indeks bo'yicha tartiblaymiz.
Tartiblangan unlilarni chapdan o'ngga unli pozitsiyalariga
qayta yozamiz va har bir undoshni o'z joyida qoldiramiz.
"""

class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = set("aeiou")
        freq = {}
        first = {}
        chars = list(s)
        for i, ch in enumerate(chars):
            if ch in vowels:
                freq[ch] = freq.get(ch, 0) + 1
                if ch not in first:
                    first[ch] = i
        order = sorted(freq, key=lambda c: (-freq[c], first[c]))
        seq = []
        for c in order:
            seq.extend([c] * freq[c])
        it = iter(seq)
        for i, ch in enumerate(chars):
            if ch in vowels:
                chars[i] = next(it)
        return "".join(chars)
