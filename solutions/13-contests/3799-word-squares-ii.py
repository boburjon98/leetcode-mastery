"""
3799. Word Squares II
https://leetcode.com/problems/word-squares-ii/

Pattern: Enumerate four distinct words and check the corner letters
Time: O(n^4)  Space: O(n^4)
Build every word square from distinct 4-letter words and return
the squares sorted by (top, left, right, bottom). n ≤ 15.

EN:
Choose four different indices for top, left, right, and bottom.
Keep a choice only when top[0] equals left[0], top[3] equals
right[0], bottom[0] equals left[3], and bottom[3] equals
right[3]. Collect the matching word tuples and sort them.

UZ:
Yuqori, chap, o'ng va pastki so'zlar uchun to'rtta turli indeks
tanlaymiz. Tanlovni faqat top[0] left[0] ga, top[3] right[0] ga,
bottom[0] left[3] ga va bottom[3] right[3] ga teng bo'lganda
saqlaymiz. Mos kelgan so'z to'rtliklarini yig'ib, saralaymiz.
"""

from typing import List


class Solution:
    def wordSquares(self, words: List[str]) -> List[List[str]]:
        ans = []
        n = len(words)
        for i in range(n):
            for j in range(n):
                if j == i:
                    continue
                if words[i][0] != words[j][0]:
                    continue
                for k in range(n):
                    if k == i or k == j:
                        continue
                    if words[i][3] != words[k][0]:
                        continue
                    for p in range(n):
                        if p == i or p == j or p == k:
                            continue
                        if words[p][0] == words[j][3] and words[p][3] == words[k][3]:
                            ans.append([words[i], words[j], words[k], words[p]])
        ans.sort()
        return ans
