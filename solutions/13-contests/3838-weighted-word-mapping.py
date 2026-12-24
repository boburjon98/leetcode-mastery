"""
3838. Weighted Word Mapping
https://leetcode.com/problems/weighted-word-mapping/

Pattern: Sum letter weights, then map the remainder backward
Time: O(total letters)  Space: O(words)
Map each word to one letter by its weight modulo 26, counting
backward from z. words length ≤ 100, word length ≤ 10.

EN:
The weight of a word is the sum of the weights of its letters.
Take that sum modulo 26. Remainder 0 maps to z, remainder 1
maps to y, and remainder 25 maps to a, so the letter is z
shifted backward by the remainder. Append one mapped letter
for each word, in order, and join them into the answer string.

UZ:
So'z og'irligi uning harflari og'irliklari yig'indisi. Shu
yig'indini 26 ga bo'lgandagi qoldiqni olamiz. Qoldiq 0 z ga,
qoldiq 1 y ga, qoldiq 25 a ga mos keladi, shuning uchun harf
z dan qoldiqcha orqaga siljigan harf. Har bir so'z uchun
tartib bilan bitta mos harf qo'shamiz va ularni javob satriga
birlashtiramiz.
"""

from typing import List


class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        out = []
        for w in words:
            total = sum(weights[ord(ch) - 97] for ch in w) % 26
            out.append(chr(ord('z') - total))
        return ''.join(out)
