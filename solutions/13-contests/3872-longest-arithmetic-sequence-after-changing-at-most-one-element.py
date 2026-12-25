"""
3872. Longest Arithmetic Sequence After Changing At Most One Element
https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/

Pattern: Prefix and suffix arithmetic runs, then one repair
Time: O(n)  Space: O(n)
Find the longest arithmetic subarray after changing at most one
element to any integer. n ≤ 1e5, so the scan must be linear.

EN:
Precompute, for every index, the longest unchanged arithmetic run
that ends there and the longest unchanged arithmetic run that starts
there. Without a change, the answer is the longest ending run.
Changing an endpoint can always continue the neighboring run by one
element, because the new value may be any integer. Changing an
interior index can also join the two sides when their neighbors
share a midpoint that is an integer. The joined length keeps a
neighboring run only when that run already uses the midpoint
difference; otherwise that side contributes just the neighbor. Any
interior change whose neighbors have an even sum also yields length
3. The answer is the best length among these repairs.

UZ:
Har indeks uchun u yerda tugaydigan eng uzun o'zgartirilmagan
arifmetik yurishni va u yerdan boshlanadigan eng uzun
o'zgartirilmagan arifmetik yurishni oldindan hisoblaymiz.
O'zgartirishsiz javob eng uzun tugash yurishidir. Chekka elementni
o'zgartirish qo'shni yurishni doim bitta elementga davom ettira
oladi, chunki yangi qiymat istalgan butun son bo'lishi mumkin.
Ichki indeksni o'zgartirish, qo'shnilarining butun o'rta nuqtasi
bo'lsa, ikki tomonni ham birlashtira oladi. Birlashtirilgan uzunlik
qo'shni yurishni faqat u yurish o'rta nuqta ayirmasidan
foydalanganda saqlaydi; aks holda o'sha tomon faqat qo'shnini
beradi. Qo'shnilari yig'indisi juft bo'lgan har qanday ichki
o'zgartirish ham 3 uzunlik beradi. Javob shu tuzatishlar orasidagi
eng yaxshi uzunlikdir.
"""


class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        if n >= 2:
            left[1] = 2
            right[n - 2] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        ans = max(left)
        for p in range(n):
            if p + 1 < n:
                ans = max(ans, right[p + 1] + 1)
            if p - 1 >= 0:
                ans = max(ans, left[p - 1] + 1)

        for p in range(1, n - 1):
            if p >= 2 and p + 2 < n:
                d_left = nums[p - 1] - nums[p - 2]
                d_right = nums[p + 2] - nums[p + 1]
                if d_left == d_right and nums[p + 1] - nums[p - 1] == 2 * d_left:
                    ans = max(ans, left[p - 1] + 1 + right[p + 1])
            if p >= 2:
                d_left = nums[p - 1] - nums[p - 2]
                if nums[p + 1] - nums[p - 1] == 2 * d_left:
                    ans = max(ans, left[p - 1] + 2)
            if p + 2 < n:
                d_right = nums[p + 2] - nums[p + 1]
                if nums[p + 1] - nums[p - 1] == 2 * d_right:
                    ans = max(ans, right[p + 1] + 2)
            if (nums[p - 1] + nums[p + 1]) % 2 == 0:
                ans = max(ans, 3)
        return ans
