"""
3640. Trionic Array II
https://leetcode.com/problems/trionic-array-ii/

Pattern: Prefix sums with increasing and decreasing runs
Time: O(n)  Space: O(n)
A trionic subarray strictly increases, then strictly decreases, then
strictly increases. Return the maximum sum of such a contiguous
subarray. n ≤ 1e5, values may be negative, and one such subarray
always exists.

EN:
Build prefix sums so every subarray sum is a difference of two
prefixes. For each peak, the left end must stay inside the increasing
run that reaches the peak, and the best left end is the one with the
smallest prefix before the peak. From that peak the array can only
decrease until one valley, the end of the decreasing run. From the
valley the right end must stay inside the following increasing run,
and the best right end is the one with the largest prefix after it.
The candidate sum is that largest prefix minus the smallest left
prefix. Scan every peak and keep the maximum.

UZ:
Prefiks yig'indilarini quramiz, shunda har bir qism yig'indisi ikki
prefiks ayirmasi bo'ladi. Har bir cho'qqi uchun chap chekka cho'qqiga
yetadigan o'suvchi yugurish ichida qolishi kerak, eng yaxshi chap
chekka esa cho'qqidan oldingi eng kichik prefiksga ega. Shu
cho'qqidan massiv faqat bitta vodiyigacha, kamayuvchi yugurish
oxirigacha kamayadi. Vodiydan o'ng chekka keyingi o'suvchi yugurish
ichida qolishi kerak, eng yaxshi o'ng chekka esa undan keyingi eng
katta prefiksga ega. Nomzod yig'indi shu eng katta prefiksdan eng
kichik chap prefiksni ayirishdir. Har bir cho'qqini ko'rib,
maksimumni saqlaymiz.
"""


class Solution:
    def maxSumTrionic(self, nums: list[int]) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x

        inc_left = [0] * n
        left_min = [0] * n
        run_min = pref[0]
        for i in range(n):
            if i == 0 or nums[i - 1] >= nums[i]:
                inc_left[i] = i
                run_min = pref[i]
            else:
                inc_left[i] = inc_left[i - 1]
                # min prefix on [inc_left, i-1] is previous run min of pref[inc_left..i-1]
            left_min[i] = run_min  # min pref[inc_left[i] .. i]
            if pref[i + 1] < run_min:
                run_min = pref[i + 1]
        # left_min[p] currently min pref[inc_left[p]..p], but we need min pref[inc_left[p]..p-1]
        # recompute cleanly
        left_need = [0] * n
        cur = None
        for i in range(n):
            if i == 0 or nums[i - 1] >= nums[i]:
                cur = pref[i]
            # min pref[inc_left[i] .. i]
            if cur is None or pref[i] < cur:
                cur = pref[i]
            left_need[i] = cur
        # For peak p, l ranges inc_left[p]..p-1, so min pref is left_need[p-1]
        # because inc_left[p]=inc_left[p-1] when increasing into p.

        inc_right = [0] * n
        inc_right[n - 1] = n - 1
        for i in range(n - 2, -1, -1):
            inc_right[i] = inc_right[i + 1] if nums[i] < nums[i + 1] else i
        # right_max[q] = max pref[r+1] for r in q+1..inc_right[q] = max pref[q+2 .. inc_right[q]+1]
        right_max_pref = [0] * n
        # compute from right: for each start of increasing run
        run_max = pref[n]
        for pos in range(n - 1, -1, -1):
            if pos == n - 1 or nums[pos] >= nums[pos + 1]:
                run_max = pref[pos + 1]
            else:
                run_max = max(pref[pos + 1], right_max_pref[pos + 1])
            right_max_pref[pos] = run_max

        best = None
        for p in range(1, n - 2):
            if nums[p - 1] >= nums[p] or nums[p] <= nums[p + 1]:
                continue
            q = p
            while q + 1 < n and nums[q] > nums[q + 1]:
                q += 1
            if q + 1 >= n or nums[q] >= nums[q + 1]:
                continue
            cand = right_max_pref[q + 1] - left_need[p - 1]
            best = cand if best is None else max(best, cand)
        return best
