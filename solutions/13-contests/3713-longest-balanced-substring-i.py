"""
3713. Longest Balanced Substring I
https://leetcode.com/problems/longest-balanced-substring-i/

Pattern: Extend every start and compare length with max frequency
Time: O(n^2)  Space: O(1)
Return the longest substring in which every distinct character
appears the same number of times. n ≤ 1000.

EN:
A single character is always balanced, so the answer is at least
1. Fix the left end and extend the right end. Keep a frequency
array, the number of distinct characters, and the highest
frequency. If every distinct character appears equally often,
the length equals that highest frequency times the distinct
count. The reverse also holds: the frequencies sum to the length
and none can exceed the highest frequency, so equality forces
every present character up to that frequency. Update the best
length whenever the equality holds.

UZ:
Bitta belgi doimo muvozanatli, shuning uchun javob kamida 1.
Chap chegarani belgilaymiz va o'ng chegarani uzaytiramiz.
Chastota massivi, turli belgilar soni va eng yuqori chastotani
saqlaymiz. Har bir turli belgi bir xil marta uchrasa, uzunlik
shu eng yuqori chastota bilan turli belgilar sonining
ko'paytmasiga teng. Teskarisi ham to'g'ri: chastotalar
yig'indisi uzunlikka teng va hech biri eng yuqori chastotadan
osha olmaydi, shuning uchun tenglik har bir mavjud belgini shu
chastotaga majbur qiladi. Tenglik bajarilganda eng yaxshi
uzunlikni yangilaymiz.
"""


class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        best = 1
        for i in range(n):
            freq = [0] * 26
            distinct = 0
            maxf = 0
            for j in range(i, n):
                idx = ord(s[j]) - 97
                if freq[idx] == 0:
                    distinct += 1
                freq[idx] += 1
                if freq[idx] > maxf:
                    maxf = freq[idx]
                if maxf * distinct == j - i + 1:
                    best = max(best, j - i + 1)
        return best
