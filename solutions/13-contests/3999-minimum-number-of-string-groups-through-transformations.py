"""
3999. Minimum Number of String Groups Through Transformations
https://leetcode.com/problems/minimum-number-of-string-groups-through-transformations/

Pattern: Even/odd necklace + least rotation
Time: O(total length)  Space: O(total length)
Groups = distinct (least_rot(even), least_rot(odd)) keys.

EN:
    A transform cyclically shifts even-index and odd-index chars independently.
    Canonical key: lex-least rotation of even subsequence and of odd subsequence
    (Duval/Booth). Distinct keys = minimum groups.

UZ:
Transform juft/toq indeks ketma-ketliklarini mustaqil aylantiradi. Kalit:
even va odd ning eng kichik rotatsiyasi (Duval/Booth). Turli kalitlar =
minimal guruhlar.
"""

from typing import List


def least_rotation(s: str) -> str:
    if not s:
        return ""
    n = len(s)
    s2 = s + s
    i, j, k = 0, 1, 0
    while i < n and j < n and k < n:
        a, b = s2[i + k], s2[j + k]
        if a == b:
            k += 1
            continue
        if a > b:
            i += k + 1
        else:
            j += k + 1
        if i == j:
            j += 1
        k = 0
    start = min(i, j)
    return s2[start : start + n]


class Solution:
    def minimumGroups(self, words: List[str]) -> int:
        seen: set[tuple[str, str]] = set()
        for w in words:
            e = w[0::2]
            o = w[1::2]
            seen.add((least_rotation(e), least_rotation(o)))
        return len(seen)
