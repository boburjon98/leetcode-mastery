"""
3347. Maximum Frequency of an Element After Performing Operations II
https://leetcode.com/problems/maximum-frequency-of-an-element-after-performing-operations-ii/

Pattern: Sort, then test reachable windows for each target
Time: O(n log n)  Space: O(n)
Each index may be changed at most once by an amount in [-k, k],
and at most numOperations indices may change. Maximize the
frequency of any value. n ≤ 1e5, values and k ≤ 1e9.

EN:
A target t can collect every element that already lies in
[t-k, t+k]. Elements already equal to t stay without spending an
operation, and each other reachable element costs one operation.
The frequency for that target is therefore the reachable count,
capped by the elements already equal to t plus the allowed
operations. Check every value that already appears. A target
that does not appear can only use operations, so also take the
densest window of length 2k and cap that coverage by
numOperations. Sorting lets both counts use binary search.

UZ:
Maqsad t allaqachon [t-k, t+k] oralig'ida yotgan har bir
elementni yig'a oladi. t ga teng elementlar amal sarflamasdan
qoladi, boshqa har bir yetib boriladigan element esa bitta amal
turadi. Shu maqsad uchun chastota yetib boriladiganlar soni
bo'lib, t ga teng elementlar va ruxsat etilgan amallar
yig'indisi bilan cheklanadi. Allaqachon uchraydigan har bir
qiymatni tekshiramiz. Uchramaydigan maqsad faqat amallardan
foydalanadi, shuning uchun uzunligi 2k bo'lgan eng zich oynani
ham olamiz va shu qamrovni numOperations bilan cheklaymiz.
Saralash ikkala sanoqqa ham ikkilik qidiruv ishlatishga imkon
beradi.
"""

from typing import List
from collections import Counter
import bisect


class Solution:
    def maxFrequency(self, nums: List[int], k: int, numOperations: int) -> int:
        nums.sort()
        freq = Counter(nums)
        ans = 0
        for value, count in freq.items():
            left = bisect.bisect_left(nums, value - k)
            right = bisect.bisect_right(nums, value + k)
            ans = max(ans, min(right - left, count + numOperations))
        right = 0
        n = len(nums)
        for left in range(n):
            while right < n and nums[right] - nums[left] <= 2 * k:
                right += 1
            ans = max(ans, min(right - left, numOperations))
        return ans
