"""
3962. Maximum Subarray Sum After at Most K Swaps
https://leetcode.com/problems/maximum-subarray-sum-after-at-most-k-swaps/

Pattern: Window heaps for the best k exchanges
Time: O(n² log k)  Space: O(n)
Maximize a subarray sum after at most k swaps of any two indices.
n ≤ 1500, so an O(n² log k) scan over windows is enough.

EN:
If every value is negative, swaps cannot beat the single largest
element. If the array has at most k negative values, those negatives
can be moved aside and the answer is the sum of every non-negative
value. Otherwise fix the left end of a window and sweep the right
end. A heap keeps the k most harmful negative values inside the
window, and another heap keeps the k largest non-negative values
outside it. Each swap can trade one inside value for one outside
value, so the best window score drops those inside negatives and
adds those outside values. The same outside heap also scores a
subarray built only from the best non-negative values that can be
gathered. The answer is the best score over every window.

UZ:
Barcha qiymatlar manfiy bo'lsa, almashtirishlar eng katta bitta
elementdan yaxshiroq natija bermaydi. Massivda ko'pi bilan k ta
manfiy qiymat bo'lsa, ularni chetga surish mumkin va javob barcha
manfiy bo'lmagan qiymatlar yig'indisidir. Aks holda oynaning chap
uchini mahkamlaymiz va o'ng uchini yuritamiz. Bir uyum oyna ichidagi
eng zararli k ta manfiy qiymatni, boshqa uyum esa tashqaridagi eng
katta k ta manfiy bo'lmagan qiymatni saqlaydi. Har almashtirish
ichki qiymatni tashqi qiymatga almashtira oladi, shuning uchun eng
yaxshi oyna bali shu ichki manfiylarni olib tashlaydi va tashqi
qiymatlarni qo'shadi. Xuddi shu tashqi uyum faqat yig'ish mumkin
bo'lgan eng yaxshi manfiy bo'lmagan qiymatlardan tuzilgan
qismmassivni ham baholaydi. Javob barcha oynalar bo'yicha eng
yaxshi balldir.
"""

import heapq


class Solution:
    def maxSum(self, nums: list[int], k: int) -> int:
        def update(heap, total, x):
            if k == 0:
                return total
            heapq.heappush(heap, x)
            total += x
            if len(heap) == k + 1:
                total -= heapq.heappop(heap)
            return total

        cnt = sum(x < 0 for x in nums)
        if cnt == len(nums):
            return max(nums)
        if cnt <= k:
            return sum(x for x in nums if x >= 0)
        prefix = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            prefix[i + 1] = prefix[i] + nums[i]
        result = 0
        dp = [0] * len(nums)
        for i in range(len(nums)):
            max_heap = []
            total1 = 0
            for j in range(i, len(nums)):
                if nums[j] < 0:
                    total1 = update(max_heap, total1, -nums[j])
                dp[j] = -total1
            min_heap = []
            total2 = 0
            for j in range(i):
                if nums[j] >= 0:
                    total2 = update(min_heap, total2, nums[j])
            for j in reversed(range(i, len(nums))):
                result = max(result, (prefix[j + 1] - prefix[i]) - dp[j] + total2)
                if nums[j] >= 0:
                    total2 = update(min_heap, total2, nums[j])
                result = max(result, total2)
        return result
