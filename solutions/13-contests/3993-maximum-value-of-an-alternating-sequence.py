"""
3993. Maximum Value of an Alternating Sequence
https://leetcode.com/problems/maximum-value-of-an-alternating-sequence/

Pattern: O(1) greedy closed form
Time: O(1)  Space: O(1)
n,s ≤ 1e9 — must not simulate the sequence.

EN:
    Start at s; adjacent steps differ by at most m and must strictly alternate.
    To maximize a peak, rise by m then fall by 1 repeatedly (rise-first). With
    length n that yields floor(n/2) rises and floor((n−1)/2) unit falls; if n
    is odd and >1 the last step can still climb. Equivalent closed form:
    s + (n//2)*m − ((n−1)//2) + (n%2 if n≠1 else 0).

UZ:
s dan boshlanadi; qo'shni farq ≤ m va qat'iy alternativ. Maksimum cho'qqi
uchun m ga ko'tarilib, 1 ga tushib (rise-first) takrorlaymiz. Uzunlik n da
floor(n/2) ta ko'tarilish va floor((n−1)/2) ta birlik tushish; n toq va >1
bo'lsa oxirgi qadam ham ko'tarilishi mumkin. Yopiq formula:
s + (n//2)*m − ((n−1)//2) + (n%2 if n≠1 else 0).
"""


class Solution:
    def maximumValue(self, n: int, s: int, m: int) -> int:
        return (
            s
            + (n // 2) * m
            - ((n - 1) // 2) * 1
            + (n % 2 if n != 1 else 0)
        )
