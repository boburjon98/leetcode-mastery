"""
3752. Lexicographically Smallest Negated Permutation that Sums to Target
https://leetcode.com/problems/lexicographically-smallest-negated-permutation-that-sums-to-target/

Pattern: Negate a largest-first subset, then sort
Time: O(n log n)  Space: O(n)
Build a length-n array whose absolute values are 1..n and whose
sum is target, choosing the lexicographically smallest array.
Return [] if impossible. n ≤ 1e5, |target| ≤ 1e10.

EN:
The positive sum of 1 through n is fixed. Negating a value k
lowers the total by 2k, so a solution exists only when the
target is reachable and has the same parity as that sum. The
needed negated sum is half the gap. Take negated values from
n downward while the remaining gap allows it, then sort the
signed values. Sorting is valid because the lexicographically
smallest array with a given multiset is the nondecreasing one,
and this choice of negated values makes the sorted array
lexicographically smallest overall.

UZ:
1 dan n gacha musbat yig'indi belgilangan. k qiymatini manfiy
qilish yig'indini 2k ga kamaytiradi, shuning uchun yechim faqat
target yetib boradigan va shu yig'indi bilan bir xil juftlikka
ega bo'lganda mavjud. Kerakli manfiy yig'indi farqning yarmi.
Qolgan farq imkon bersa, manfiy qiymatlarni n dan pastga qarab
olamiz, so'ng ishorali qiymatlarni saralaymiz. Saralash
to'g'ri, chunki berilgan multiset uchun leksikografik eng
kichik massiv kamaymaydigan massivdir va manfiy qiymatlarning
bu tanlovi saralangan massivni umuman eng kichik qiladi.
"""

from typing import List


class Solution:
    def lexSmallestNegatedPerm(self, n: int, target: int) -> List[int]:
        total = n * (n + 1) // 2
        if abs(target) > total or (total - target) % 2:
            return []
        delta = (total - target) // 2
        neg = [False] * (n + 1)
        for k in range(n, 0, -1):
            if delta >= k:
                neg[k] = True
                delta -= k
        vals = [(-k if neg[k] else k) for k in range(1, n + 1)]
        vals.sort()
        return vals
