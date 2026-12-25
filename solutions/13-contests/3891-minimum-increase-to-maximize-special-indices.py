"""
3891. Minimum Increase to Maximize Special Indices
https://leetcode.com/problems/minimum-increase-to-maximize-special-indices/

Pattern: Peak selection DP on a path
Time: O(n)  Space: O(1)
Raise values so as many interior indices as possible are strict peaks,
then use the fewest increments. n ≤ 1e5, values ≤ 1e9.

EN:
An index can become special only by raising that index: raising a
neighbor can only make a peak harder. Two special indices cannot be
adjacent, because each must be strictly greater than the other. Any
interior index can be raised above its two original neighbors, so the
maximum number of special indices is the largest set of non-adjacent
interior positions.

Scan those positions from left to right and keep two states. One state
does not use the previous position as a peak, and the other does. To
skip the current position, keep the better peak count of the two
previous states and, on a tie, the smaller cost. To use the current
position, the previous position must have been skipped, and the cost
is the previous skip cost plus the raises needed to exceed both
original neighbors. After the last position, return the cost of the
state with more peaks, or the cheaper cost when the counts tie.

UZ:
Indeks faqat o'sha indeksni ko'tarish bilan maxsus bo'la oladi:
qo'shnini ko'tarish cho'qqini faqat qiyinlashtiradi. Ikki maxsus
indeks yonma-yon bo'lolmaydi, chunki har biri ikkinchisidan qat'iy
katta bo'lishi kerak. Har ichki indeksni ikki asl qo'shnisidan
yuqoriga ko'tarish mumkin, shuning uchun maxsus indekslarning eng
ko'p soni yonma-yon bo'lmagan ichki o'rinlarning eng katta to'plami.

Shu o'rinlarni chapdan o'ngga yuramiz va ikki holatni saqlaymiz.
Biri oldingi o'rinni cho'qqi qilmaydi, ikkinchisi qiladi. Joriy
o'rinni o'tkazib yuborish uchun oldingi ikki holatning yaxshiroq
cho'qqi sonini, teng bo'lsa kichikroq narxni olamiz. Joriy o'rinni
olish uchun oldingi o'rin o'tkazilgan bo'lishi kerak, narx esa
oldingi o'tkazish narxi plus ikkala asl qo'shnidan oshish uchun
kerakli ko'tarishlar. Oxirgi o'rindan keyin cho'qqisi ko'proq
holatning narxini, sonlar teng bo'lsa arzonrog'ini qaytaramiz.
"""


class Solution:
    def minIncrease(self, nums: list[int]) -> int:
        n = len(nums)
        not_cnt, not_cost = 0, 0
        peak_cnt, peak_cost = -1, 0
        for i in range(1, n - 1):
            need = max(0, max(nums[i - 1], nums[i + 1]) + 1 - nums[i])
            skip_cnt = max(not_cnt, peak_cnt)
            skip_cost = min(
                cost
                for cnt, cost in ((not_cnt, not_cost), (peak_cnt, peak_cost))
                if cnt == skip_cnt
            )
            take_cnt = not_cnt + 1
            take_cost = not_cost + need
            not_cnt, not_cost = skip_cnt, skip_cost
            peak_cnt, peak_cost = take_cnt, take_cost
        if peak_cnt > not_cnt:
            return peak_cost
        if not_cnt > peak_cnt:
            return not_cost
        return min(not_cost, peak_cost)
