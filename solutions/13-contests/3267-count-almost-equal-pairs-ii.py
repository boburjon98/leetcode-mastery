"""
3267. Count Almost Equal Pairs II
https://leetcode.com/problems/count-almost-equal-pairs-ii/

Pattern: Pad to equal width and enumerate at most two swaps
Time: O(n w^4)  Space: O(n + w^4)
Two numbers are almost equal when at most two digit swaps,
on either number, can make them equal. A swap may create a
leading zero. n ≤ 5000, nums[i] < 1e7.

EN:
Padding every number with leading zeros to the same width
makes a swap that creates a leading zero comparable with the
other values. One swap on either number, or two swaps split
across the two numbers, can be mirrored onto a single number,
because a swap reverses itself. So it is enough to generate
every padded form reachable by at most two swaps of the
current number and count how many earlier numbers equal one
of those forms.

UZ:
Har bir sonni bir xil kenglikkacha bosh nollar bilan
to'ldirish bosh nol hosil qiladigan almashtirishni boshqa
qiymatlar bilan solishtirish imkonini beradi. Istalgan sondagi
bitta almashtirish yoki ikki songa bo'lingan ikkita
almashtirish bitta songa ko'chirilishi mumkin, chunki
almashtirish o'zini teskari qiladi. Shuning uchun joriy
sonning ko'pi bilan ikki almashtirishda yetib boriladigan
har bir to'ldirilgan shaklni hosil qilish va oldingi
sonlardan nechtasi shu shakllardan biriga tengligini sanash
yetarli.
"""


from typing import List
from collections import defaultdict


class Solution:
    def countPairs(self, nums: List[int]) -> int:
        width = max(len(str(x)) for x in nums)
        pads = [str(x).zfill(width) for x in nums]
        freq = defaultdict(int)
        ans = 0
        for p in pads:
            chars = list(p)
            variants = {p}
            for i in range(width):
                for j in range(i + 1, width):
                    chars[i], chars[j] = chars[j], chars[i]
                    variants.add("".join(chars))
                    for a in range(width):
                        for b in range(a + 1, width):
                            chars[a], chars[b] = chars[b], chars[a]
                            variants.add("".join(chars))
                            chars[a], chars[b] = chars[b], chars[a]
                    chars[i], chars[j] = chars[j], chars[i]
            for v in variants:
                ans += freq[v]
            freq[p] += 1
        return ans
