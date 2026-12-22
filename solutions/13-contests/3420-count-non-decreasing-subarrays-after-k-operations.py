"""
3420. Count Non-Decreasing Subarrays After K Operations
https://leetcode.com/problems/count-non-decreasing-subarrays-after-k-operations/

Pattern: Next-greater binary lifting of raise costs
Time: O(n log n)  Space: O(n log n)
Count subarrays that can be made non-decreasing by at most k
increments. n ≤ 1e5, so checking every subarray is too slow.

EN:
To make a subarray non-decreasing with increments only, each
element must be raised to the maximum value seen so far in
that subarray. Precompute, for every index, the next strictly
greater value and the cost of raising the stretch before it.
Binary lifting then jumps across those stretches and sums the
raise costs. For each left endpoint, binary search the
farthest right endpoint whose raise cost is at most k, and
add every feasible length that ends there.

UZ:
Faqat oshirish bilan qism massivni kamaymaydigan qilish
uchun har bir element shu qismda shu paytgacha ko'rilgan
eng katta qiymatgacha ko'tarilishi kerak. Har bir indeks
uchun keyingi qat'iy katta qiymatni va undan oldingi
oraliqni ko'tarish narxini oldindan hisoblaymiz. Ikkilik
ko'tarish shu oraliqlar bo'ylab sakrab, ko'tarish
narxlarini yig'adi. Har bir chap chegara uchun ko'tarish
narxi k dan oshmaydigan eng uzoq o'ng chegarani ikkilik
qidiruv bilan topamiz va u yerda tugaydigan barcha mumkin
uzunliklarni qo'shamiz.
"""

from typing import List


class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        nxt = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] <= nums[i]:
                stack.pop()
            nxt[i] = stack[-1] if stack else n
            stack.append(i)

        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x

        LOG = 17
        up = [[n] * n for _ in range(LOG)]
        cost = [[0] * n for _ in range(LOG)]
        for i in range(n):
            up[0][i] = nxt[i]
            if nxt[i] < n:
                # raise nums[i+1..nxt[i]-1] up to nums[i]
                cost[0][i] = nums[i] * (nxt[i] - i - 1) - (pref[nxt[i]] - pref[i + 1])
        for p in range(1, LOG):
            prev_up = up[p - 1]
            prev_cost = cost[p - 1]
            cur_up = up[p]
            cur_cost = cost[p]
            for i in range(n):
                mid = prev_up[i]
                if mid >= n:
                    cur_up[i] = n
                    cur_cost[i] = prev_cost[i]
                else:
                    cur_up[i] = prev_up[mid]
                    cur_cost[i] = prev_cost[i] + prev_cost[mid]

        def window_cost(L, R):
            p = L
            total = 0
            for pw in range(LOG - 1, -1, -1):
                np = up[pw][p]
                if np <= R:
                    total += cost[pw][p]
                    p = np
            if p < R:
                total += nums[p] * (R - p) - (pref[R + 1] - pref[p + 1])
            return total

        ans = 0
        for L in range(n):
            lo, hi = L, n - 1
            best = L - 1
            while lo <= hi:
                mid = (lo + hi) // 2
                if window_cost(L, mid) <= k:
                    best = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            ans += best - L + 1
        return ans
