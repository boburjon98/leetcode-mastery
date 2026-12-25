"""
3960. Frequency Balance Subarray
https://leetcode.com/problems/frequency-balance-subarray/

Pattern: Enumerate ends + freq-of-freq maps
Time: O(n²)  Space: O(n)
Balanced ⇔ one distinct value, or frequencies are exactly {f, 2f}.

EN:
    Fix left i, extend right j. Maintain value→count and count→(#values).
    Valid if one distinct value, or exactly two distinct frequencies with
    the larger twice the smaller. Track max length.

UZ:
Chap i ni fix, o'ng j ni kengaytiramiz. value→count va count→(nechta)
saqlaymiz. Yaroqli: bitta distinct, yoki aynan ikki chastota va kattasi
kichigining ikki barobari. Maksimal uzunlikni kuzatamiz.
"""

from typing import Dict, List


class Solution:
    def getLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        for i in range(n):
            freq: Dict[int, int] = {}
            cnt_freq: Dict[int, int] = {}
            for j in range(i, n):
                x = nums[j]
                old = freq.get(x, 0)
                if old > 0:
                    cnt_freq[old] -= 1
                    if cnt_freq[old] == 0:
                        del cnt_freq[old]
                freq[x] = old + 1
                cnt_freq[freq[x]] = cnt_freq.get(freq[x], 0) + 1

                if len(freq) == 1:
                    if j - i + 1 > ans:
                        ans = j - i + 1
                elif len(cnt_freq) == 2:
                    f1, f2 = min(cnt_freq), max(cnt_freq)
                    if f2 == 2 * f1 and j - i + 1 > ans:
                        ans = j - i + 1
        return ans
