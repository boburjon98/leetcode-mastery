"""
3926. Count Valid Word Occurrences
https://leetcode.com/problems/count-valid-word-occurrences/

Pattern: Linear tokenize + frequency map
Time: O(|s| + Σ|queries|)  Space: O(|s|)
Join chunks, split into maximal letter/joiner-hyphen words, answer queries.

EN:
    Concatenate chunks. A word starts at a letter and continues through
    letters or a hyphen whose neighbors are both letters. Other characters
    (spaces, stray hyphens) are separators. Count tokens, then look up each
    query.

UZ:
chunklarni birlashtiramiz. So'z harfdan boshlanadi va harflar yoki ikki
tomoni harf bo'lgan defis orqali davom etadi. Qolgan belgilar ajratuvchi.
Tokenlarni sanab, har so'rovni jadvaldan olamiz.
"""

from collections import Counter
from typing import List


class Solution:
    def countWordOccurrences(
        self, chunks: List[str], queries: List[str]
    ) -> List[int]:
        s = "".join(chunks)
        n = len(s)

        def is_letter(c: str) -> bool:
            return "a" <= c <= "z"

        cnt: Counter[str] = Counter()
        i = 0
        while i < n:
            if not is_letter(s[i]):
                i += 1
                continue
            j = i
            while j < n:
                if is_letter(s[j]):
                    j += 1
                    continue
                if (
                    s[j] == "-"
                    and j + 1 < n
                    and is_letter(s[j - 1])
                    and is_letter(s[j + 1])
                ):
                    j += 1
                    continue
                break
            cnt[s[i:j]] += 1
            i = j
        return [cnt[q] for q in queries]
