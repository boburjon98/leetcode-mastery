"""
49. Group Anagrams
https://leetcode.com/problems/group-anagrams/

Pattern: Arrays & Hashing — canonical key per anagram class.
Time: O(n * k) with count-key (k = max word length)
Space: O(n * k)
"""

from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
        for s in strs:
            freq = [0] * 26
            for ch in s:
                freq[ord(ch) - 97] += 1
            groups[tuple(freq)].append(s)
        return list(groups.values())
