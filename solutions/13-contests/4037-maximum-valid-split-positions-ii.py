"""
4037. Maximum Valid Split Positions II
https://leetcode.com/problems/maximum-valid-split-positions-ii/

Pattern: Prefix/suffix GCD + sparse table + optional one delete
Time: O(n log n)  Space: O(n log n)
Valid split iff both halves share the array GCD.

EN:
    Without deletion, score is max(0, R−L) where L/R are the first/last
    indices whose prefix/suffix GCD equals the global G. For each removed
    index j, recompute that G′ and binary-search the new L′/R′ with a
    range-GCD sparse table; take the best score.

UZ:
O'chirmasdan score = max(0, R−L); L/R — prefiks/suffiks GCD global G ga
teng bo'lgan birinchi/oxirgi indekslar. Har bir o'chirilgan j uchun G′ ni
hisoblab, sparse table bilan yangi L′/R′ ni binary search qilamiz; eng yaxshi
score ni olamiz.
"""

from math import gcd
from typing import List


class Solution:
    def maxValidSplits(self, nums: List[int]) -> int:
        n = len(nums)
        LOG = max(1, n.bit_length())
        st = [nums[:]]
        for k in range(1, LOG):
            prev = st[k - 1]
            span = 1 << (k - 1)
            st.append(
                [gcd(prev[i], prev[i + span]) for i in range(n - (1 << k) + 1)]
            )

        def rgcd(l: int, r: int) -> int:
            if l > r:
                return 0
            k = (r - l + 1).bit_length() - 1
            return gcd(st[k][l], st[k][r - (1 << k) + 1])

        pref = [0] * n
        pref[0] = nums[0]
        for i in range(1, n):
            pref[i] = gcd(pref[i - 1], nums[i])
        suf = [0] * n
        suf[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suf[i] = gcd(suf[i + 1], nums[i])

        G = pref[n - 1]
        L = next(i for i in range(n) if pref[i] == G)
        R = next(i for i in range(n - 1, -1, -1) if suf[i] == G)
        ans = max(0, R - L)

        def Gp_of(j: int) -> int:
            if j == 0:
                return suf[1]
            if j == n - 1:
                return pref[n - 2]
            return gcd(pref[j - 1], suf[j + 1])

        def score_remove(j: int) -> int:
            if n < 3:
                return 0
            Go = Gp_of(j)

            def pref_wo(p: int) -> int:
                if p < j:
                    return rgcd(0, p)
                return gcd(rgcd(0, j - 1), rgcd(j + 1, p))

            def suf_wo(p: int) -> int:
                if p > j:
                    return rgcd(p, n - 1)
                return gcd(rgcd(p, j - 1), rgcd(j + 1, n - 1))

            lo, hi = 0, n - 2
            L_rank = n - 2
            while lo <= hi:
                mid = (lo + hi) // 2
                p = mid if mid < j else mid + 1
                if pref_wo(p) == Go:
                    L_rank = mid
                    hi = mid - 1
                else:
                    lo = mid + 1

            lo, hi = 0, n - 2
            R_rank = 0
            while lo <= hi:
                mid = (lo + hi) // 2
                p = mid if mid < j else mid + 1
                if suf_wo(p) == Go:
                    R_rank = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            return max(0, R_rank - L_rank)

        for j in range(n):
            ans = max(ans, score_remove(j))
        return ans
