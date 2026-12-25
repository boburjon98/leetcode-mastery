"""
3984. Divisible Game
https://leetcode.com/problems/divisible-game/

Pattern: Enumerate k + Kadane on ±nums
Time: O(n · D)  Space: O(n + D)
For fixed k, Alice − Bob = max subarray of +x (if k|x) else −x.

EN:
    Collect all divisors of nums as candidate k (>1). Also take the smallest
    integer >1 that divides nothing (handles all-ones). Run Kadane on the
    ± contribution array; keep max difference, breaking ties by smaller k.
    Answer = (diff · k) mod 10⁹+7.

UZ:
nums divisorlarini k>1 nomzod sifatida yig'amiz. Hech narsani bo'lmaydigan
eng kichik >1 ni ham qo'shamiz (hammasi 1 holati). ± hissa massivida
Kadane; max farq, tenglikda kichikroq k. Javob = (diff · k) mod 10⁹+7.
"""

from typing import List


class Solution:
    def divisibleGame(self, nums: List[int]) -> int:
        MOD = 10**9 + 7

        def kadane(arr: list[int]) -> int:
            best = cur = arr[0]
            for x in arr[1:]:
                cur = x if cur + x < x else cur + x
                if cur > best:
                    best = cur
            return best

        divs: set[int] = set()
        for x in nums:
            i = 1
            while i * i <= x:
                if x % i == 0:
                    divs.add(i)
                    divs.add(x // i)
                i += 1

        k0 = 2
        while k0 in divs:
            k0 += 1

        best_diff = kadane([-x for x in nums])
        best_k = k0

        for k in divs:
            if k <= 1:
                continue
            contrib = [x if x % k == 0 else -x for x in nums]
            d = kadane(contrib)
            if d > best_diff or (d == best_diff and k < best_k):
                best_diff = d
                best_k = k

        return (best_diff * best_k) % MOD
