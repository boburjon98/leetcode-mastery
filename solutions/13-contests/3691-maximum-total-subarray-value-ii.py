"""
3691. Maximum Total Subarray Value II
https://leetcode.com/problems/maximum-total-subarray-value-ii/

Pattern: Sparse table plus a heap of best remaining subarrays
Time: O((n + k) log n)  Space: O(n log n)
Choose exactly k distinct subarrays and maximize the sum of
max minus min. n ≤ 5e4 and k ≤ 1e5.

EN:
Build sparse tables for range maximum and range minimum. For a
fixed left end, extending the right end can only raise the maximum
and lower the minimum, so the subarray value never decreases as the
subarray grows. The best remaining subarray for each left end is
therefore the longest one not yet chosen. Push every left end with
its full suffix into a max heap. Pop the best subarray k times, add
its value, and if a shorter subarray with the same left end remains,
push that next candidate. The sum of the popped values is the answer.

UZ:
Oraliq maksimum va oraliq minimum uchun siyrak jadvallar quramiz.
Chap uch mahkam bo'lsa, o'ng uchni uzaytirish maksimumi faqat
oshirishi va minimumni faqat pasaytirishi mumkin, shuning uchun
qismmassiv qiymati o'sgan sari kamaymaydi. Har chap uch uchun
qolgan eng yaxshi qismmassiv shuning uchun hali tanlanmagan eng
uzunidir. Har chap uchni to'liq suffiksi bilan max uyumga
qo'yamiz. Eng yaxshi qismmassivni k marta chiqarib qiymatini
qo'shamiz va xuddi shu chap uchli qisqaroq qismmassiv qolgan
bo'lsa, keyingi nomzodni qo'yamiz. Chiqarilgan qiymatlar yig'indisi
javobdir.
"""


class Solution:
    def maxTotalValue(self, nums: list[int], k: int) -> int:
        import heapq

        n = len(nums)
        lg = [0] * (n + 1)
        for i in range(2, n + 1):
            lg[i] = lg[i >> 1] + 1
        maxlog = lg[n] + 1
        fmax = [nums[:]]
        fmin = [nums[:]]
        j = 1
        while (1 << j) <= n:
            span = 1 << j
            half = span >> 1
            prev_max = fmax[-1]
            prev_min = fmin[-1]
            cur_max = [0] * (n - span + 1)
            cur_min = [0] * (n - span + 1)
            for i in range(n - span + 1):
                a = prev_max[i]
                b = prev_max[i + half]
                cur_max[i] = a if a >= b else b
                a = prev_min[i]
                b = prev_min[i + half]
                cur_min[i] = a if a <= b else b
            fmax.append(cur_max)
            fmin.append(cur_min)
            j += 1

        def range_max(l, r):
            p = lg[r - l + 1]
            a = fmax[p][l]
            b = fmax[p][r - (1 << p) + 1]
            return a if a >= b else b

        def range_min(l, r):
            p = lg[r - l + 1]
            a = fmin[p][l]
            b = fmin[p][r - (1 << p) + 1]
            return a if a <= b else b

        heap = []
        for l in range(n):
            heapq.heappush(heap, (-(range_max(l, n - 1) - range_min(l, n - 1)), l, n - 1))
        ans = 0
        for _ in range(k):
            neg, l, r = heapq.heappop(heap)
            ans -= neg
            if r > l:
                r -= 1
                heapq.heappush(heap, (-(range_max(l, r) - range_min(l, r)), l, r))
        return ans
