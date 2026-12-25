"""
3839. Number of Prefix Connected Groups
https://leetcode.com/problems/number-of-prefix-connected-groups/

Pattern: Count words that share the same length-k prefix
Time: O(n * k)  Space: O(n * k)
Two words are prefix-connected when their first k characters match.
Words shorter than k join no group. Return how many groups contain
at least two words. Duplicate strings are separate words.

EN:
Ignore every word shorter than k. Count the remaining words by their
first k characters. Each prefix that appears at least twice is one
connected group, because every pair of words with that prefix is
prefix-connected. Prefixes that appear once do not form a group.

UZ:
k dan qisqa har bir so'zni e'tiborsiz qoldiramiz. Qolgan so'zlarni
birinchi k belgisi bo'yicha sanaymiz. Kamida ikki marta uchragan har
bir prefiks bitta bog'langan guruhdir, chunki shu prefiksli har bir
juft so'z prefiks bo'yicha bog'langan. Bir marta uchragan prefikslar
guruh hosil qilmaydi.
"""


class Solution:
    def prefixConnected(self, words: list[str], k: int) -> int:
        from collections import Counter

        cnt = Counter(w[:k] for w in words if len(w) >= k)
        return sum(1 for v in cnt.values() if v >= 2)
