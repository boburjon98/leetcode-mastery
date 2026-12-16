"""
4059. Lexicographically Largest Power Array
https://leetcode.com/problems/lexicographically-largest-power-array/

Pattern: Greedy bit partition (keep reorderable groups)
Time: O(15 * n)  Space: O(n)
nums[i] < 2^15

EN:
power[i] = longest prefix of a permutation where bit (14-i) is set.
Lex-maximize from MSB down. Maintain groups that can still be rearranged
without hurting higher bits. For bit b, walk groups left to right: all-ones
groups stay and add to the prefix count; at the first mixed group, put ones
before zeros (split into two groups) and stop — later groups must not move
past that split for this bit, but remain free for lower bits.

UZ:
power[i] — permutatsiyaning bit (14-i) yoqilgan eng uzun prefiksi.
MSB dan pastga lex-max. Hali erkin qayta tartiblanadigan guruhlarni
saqlaymiz. Bit b uchun chapdan: hammasi 1 bo'lgan guruhlar prefiksga
qo'shiladi; birinchi aralash guruhda ones oldin, zeros keyin (ikki guruhga
ajratamiz) va to'xtaymiz — keyingi guruhlar shu bit uchun siljimaydi, lekin
past bitlar uchun erkin.
"""

from typing import List


class Solution:
    def largestPower(self, nums: List[int]) -> List[int]:
        result: list[int] = []
        groups: list[list[int]] = [nums[:]]
        for i in reversed(range(15)):
            prefix = 0
            for j, group in enumerate(groups):
                ones = [x for x in group if x & (1 << i)]
                prefix += len(ones)
                if len(ones) != len(group):
                    if ones:
                        zeros = [x for x in group if not x & (1 << i)]
                        groups[j : j + 1] = [ones, zeros]
                    break
            result.append(prefix)
        return result
