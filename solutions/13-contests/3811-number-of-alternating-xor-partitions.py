"""
3811. Number of Alternating XOR Partitions
https://leetcode.com/problems/number-of-alternating-xor-partitions/

Pattern: Prefix XOR maps for the next required block XOR
Time: O(n)  Space: O(n)
Count partitions whose block XORs alternate target1, target2,
starting with target1. Answer modulo 1e9+7. n ≤ 1e5.

EN:
Walk the array while tracking the prefix XOR. A block ending at the
current prefix has XOR equal to a target exactly when an earlier
prefix XOR differs from the current one by that target. Keep two
maps: ways whose next block must be target1, and ways whose next
block must be target2. Finishing a target1 block feeds the target2
map, and finishing a target2 block feeds the target1 map. The answer
is the number of ways that finish a block at the final prefix.

UZ:
Massivni prefiks XOR ni kuzatib yuramiz. Joriy prefiksda tugaydigan
blokning XOR i nishonga teng bo'lishi uchun oldingi prefiks XOR
joriyidan shu nishon bilan farq qilishi kerak. Ikki xarita
saqlaymiz: keyingi blok target1 bo'lishi kerak bo'lgan yo'llar va
keyingi blok target2 bo'lishi kerak bo'lgan yo'llar. target1
blokini tugatish target2 xaritasini to'ldiradi, target2 blokini
tugatish esa target1 xaritasini to'ldiradi. Javob oxirgi prefiksda
blokni tugatgan yo'llar sonidir.
"""

from typing import List


class Solution:
    def alternatingXOR(self, nums: List[int], target1: int, target2: int) -> int:
        MOD = 10**9 + 7
        ways1 = {0: 1}  # prefix xor -> ways where next block must be target1
        ways2 = {}
        px = 0
        end1 = 0
        end2 = 0
        for x in nums:
            px ^= x
            # finish a block with xor target1: previous state expected target1
            end2 = ways1.get(px ^ target1, 0)
            # finish a block with xor target2: previous state expected target2
            end1 = ways2.get(px ^ target2, 0)
            ways1[px] = (ways1.get(px, 0) + end1) % MOD
            ways2[px] = (ways2.get(px, 0) + end2) % MOD
        return (end1 + end2) % MOD
