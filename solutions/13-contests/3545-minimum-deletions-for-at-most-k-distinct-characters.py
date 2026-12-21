"""
3545. Minimum Deletions for At Most K Distinct Characters
https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

Pattern: Drop the rarest characters first
Time: O(n + |Σ| log |Σ|)  Space: O(|Σ|)
Delete the fewest characters so at most k distinct letters
remain. n ≤ 16, k ≤ 16.

EN:
Count every character. If there are already at most k distinct
letters, no deletion is needed. Otherwise sort the frequencies
and delete every occurrence of the rarest letters until only
k distinct letters would remain. That cost is the sum of the
frequencies that are thrown away.

UZ:
Har bir belgini sanaymiz. Allaqachon ko'pi bilan k ta farqli
harf bo'lsa, o'chirish kerak emas. Aks holda chastotalarni
saralab, faqat k ta farqli harf qolguncha eng kam uchraydigan
harflarning barcha uchrashlarini o'chiramiz. Narx tashlab
yuborilgan chastotalar yig'indisidir.
"""


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        if len(freq) <= k:
            return 0
        counts = sorted(freq.values())
        return sum(counts[: len(counts) - k])
