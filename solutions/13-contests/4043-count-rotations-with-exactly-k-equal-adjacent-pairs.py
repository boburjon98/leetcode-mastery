"""
4043. Count Rotations With Exactly K Equal Adjacent Pairs
https://leetcode.com/problems/count-rotations-with-exactly-k-equal-adjacent-pairs/

Pattern: Enumerate rotations and count equal neighbors
Time: O(n²)  Space: O(n)
Count cyclic rotations whose linear adjacent equal pairs equal k.
n ≤ 100, so checking every rotation is enough.

EN:
There are n rotations, one for each starting index. Build the rotation
by moving the prefix of that length to the end. Its score is the
number of positions i from 0 to n-2 where the character equals the
next character. The wrap-around pair is not part of the score. Add
one to the answer whenever that score equals k.

UZ:
n ta aylanish bor, har boshlanish indeksi uchun bittadan. Shu
uzunlikdagi prefiksni oxiriga ko'chirib aylanishni yasaymiz. Uning
balli 0 dan n-2 gacha, belgi keyingi belgiga teng bo'lgan o'rinlar
soni. Aylanma juftlik ballga kirmaydi. Ball k ga teng bo'lsa,
javobga bir qo'shamiz.
"""


class Solution:
    def countRotations(self, s: str, k: int) -> int:
        n = len(s)
        ans = 0
        for r in range(n):
            rot = s[r:] + s[:r]
            score = sum(1 for i in range(n - 1) if rot[i] == rot[i + 1])
            if score == k:
                ans += 1
        return ans
