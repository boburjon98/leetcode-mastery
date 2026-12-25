"""
3307. Find the K-th Character in String Game II
https://leetcode.com/problems/find-the-k-th-character-in-string-game-ii/

Pattern: Undo the doubling operations from the end
Time: O(operations)  Space: O(1)
Start from "a" and double the word each operation. Return the
k-th character, 1-indexed. k ≤ 1e14, operations ≤ 100.

EN:
Each operation doubles the current word. After i operations the
first half has length 2^i. Walk operations from last to first.
If k lies in the second half, subtract that half length, and if
the operation shifted letters, count one shift. If k lies in
the first half, the character is unchanged by this operation.
The process ends at the initial letter a, so the answer is a
shifted forward by the counted shifts, wrapping after z.

UZ:
Har bir amal joriy so'zni ikki barobar qiladi. i ta amaldan
keyin birinchi yarmi uzunligi 2^i. Amallarni oxiridan boshiga
yuramiz. k ikkinchi yarmida bo'lsa, shu yarim uzunlikni
ayiramiz va amal harflarni siljitgan bo'lsa, bitta siljish
sanaymiz. k birinchi yarmida bo'lsa, bu amal harfni
o'zgartirmaydi. Jarayon boshlang'ich a harfida tugaydi, shuning
uchun javob a dan sanalgan siljishlarcha oldinga, z dan keyin
aylanib, siljigan harf.
"""

from typing import List


class Solution:
    def kthCharacter(self, k: int, operations: List[int]) -> str:
        shift = 0
        # k is 1-indexed
        for i in range(len(operations) - 1, -1, -1):
            half = 1 << i
            if k > half:
                k -= half
                if operations[i] == 1:
                    shift += 1
        return chr(ord('a') + shift % 26)
