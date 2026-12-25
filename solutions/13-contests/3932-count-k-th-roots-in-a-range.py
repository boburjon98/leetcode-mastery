"""
3932. Count K-th Roots in a Range
https://leetcode.com/problems/count-k-th-roots-in-a-range/

Pattern: Binary search k-th root
Time: O(k log r)  Space: O(1)
Count y ∈ [l,r] equal to x^k for some integer x. r ≤ 1e9, k ≤ 30.

EN:
    floor-kth-root: largest x with x^k ≤ bound (overflow-safe multiply).
    hi = floor(r^{1/k}); lo = 0 if l=0 else floor((l−1)^{1/k})+1.
    Answer is max(0, hi−lo+1).

UZ:
floor-k-ildiz: x^k ≤ chegaradagi eng katta x (overflow dan himoyalangan).
hi = floor(r^{1/k}); lo = l=0 bo'lsa 0, aks holda floor((l−1)^{1/k})+1.
Javob max(0, hi−lo+1).
"""


class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:
        def kth_root_floor(x: int) -> int:
            if k == 1:
                return x
            lo, hi = 0, x
            while lo < hi:
                mid = (lo + hi + 1) // 2
                p = 1
                ok = True
                for _ in range(k):
                    p *= mid
                    if p > x:
                        ok = False
                        break
                if ok:
                    lo = mid
                else:
                    hi = mid - 1
            return lo

        hi = kth_root_floor(r)
        lo = 0 if l == 0 else kth_root_floor(l - 1) + 1
        return max(0, hi - lo + 1)
