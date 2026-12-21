"""
3533. Concatenated Divisibility
https://leetcode.com/problems/concatenated-divisibility/

Pattern: Bitmask DP of remaining suffixes, then greedy smallest next value
Time: O(2^n * k * n)  Space: O(2^n * k)
Concatenate a permutation of nums and keep the result divisible
by k. Return the lexicographically smallest such list, or [].
n ≤ 13, k ≤ 100.

EN:
can[mask][rem] is true when the unused numbers, those whose bits
are not in mask, can be appended after a prefix whose remainder is
rem and finish with remainder 0. The full mask succeeds only at
remainder 0. For every smaller mask, a remainder works if some
unused number leads to a remainder that the next mask can finish.
If the empty mask cannot finish from remainder 0, no permutation
works. Otherwise build the answer by trying unused numbers from
smallest value to largest and taking the first one whose new
remainder can still finish.

UZ:
can[mask][rem] — maskda biti yo'q ishlatilmagan sonlarni qoldig'i
rem bo'lgan prefiksdan keyin qo'shib, qoldiq 0 bilan tugatish
mumkinligini bildiradi. To'liq mask faqat qoldiq 0 da muvaffaqiyatli.
Har bir kichikroq mask uchun qoldiq ishlaydi, agar biror
ishlatilmagan son keyingi mask tugata oladigan qoldiqqa olib kelsa.
Bo'sh mask qoldiq 0 dan tugata olmasa, hech qanday permutatsiya
ishlamaydi. Aks holda javobni ishlatilmagan sonlarni kichik
qiymatdan kattasiga qarab sinab, yangi qoldig'i hali ham tugay
oladigan birinchisini olib quramiz.
"""

from typing import List


class Solution:
    def concatenatedDivisibility(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        order = sorted(range(n), key=lambda i: nums[i])
        lens = [len(str(x)) for x in nums]
        pow10 = [pow(10, L, k) for L in lens]
        full = (1 << n) - 1
        # can[mask][rem]: unused numbers (bits not in mask) can finish from remainder rem
        can = [[False] * k for _ in range(1 << n)]
        can[full][0] = True
        for mask in range(full - 1, -1, -1):
            for rem in range(k):
                ok = False
                for i in range(n):
                    if mask & (1 << i):
                        continue
                    nrem = (rem * pow10[i] + nums[i]) % k
                    if can[mask | (1 << i)][nrem]:
                        ok = True
                        break
                can[mask][rem] = ok
        if not can[0][0]:
            return []
        ans = []
        mask = 0
        rem = 0
        for _ in range(n):
            for i in order:
                if mask & (1 << i):
                    continue
                nrem = (rem * pow10[i] + nums[i]) % k
                if can[mask | (1 << i)][nrem]:
                    ans.append(nums[i])
                    mask |= 1 << i
                    rem = nrem
                    break
        return ans
