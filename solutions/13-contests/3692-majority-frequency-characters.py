"""
3692. Majority Frequency Characters
https://leetcode.com/problems/majority-frequency-characters/

Pattern: Group characters by frequency and keep the largest group
Time: O(n)  Space: O(1)
The majority frequency group is the frequency shared by the most
distinct characters. A tie goes to the larger frequency. The answer
characters may be returned in any order. The string length is at
most 100.

EN:
Count how often each character appears, then collect the characters
that share each frequency. Scan those groups and keep the one with
the most characters. If two groups have the same size, keep the
group whose frequency is larger. Join the winning characters into
the returned string.

UZ:
Har bir belgi necha marta uchrashini sanaymiz, keyin bir xil
chastotaga ega belgilarni yig'amiz. Shu guruhlarni ko'rib, eng ko'p
belgiga ega guruhni saqlaymiz. Ikki guruh hajmi teng bo'lsa,
chastotasi kattaroq guruhni olamiz. G'olib belgilarni javob
satriga birlashtiramiz.
"""


class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        from collections import Counter

        freq = Counter(s)
        groups = {}
        for ch, k in freq.items():
            groups.setdefault(k, []).append(ch)
        best_k = None
        best_size = -1
        for k, chars in groups.items():
            if len(chars) > best_size or (len(chars) == best_size and k > best_k):
                best_size = len(chars)
                best_k = k
        return "".join(groups[best_k])
