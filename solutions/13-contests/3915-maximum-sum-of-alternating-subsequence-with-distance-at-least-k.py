"""
3915. Maximum Sum of Alternating Subsequence With Distance at Least K
https://leetcode.com/problems/maximum-sum-of-alternating-subsequence-with-distance-at-least-k/

Pattern: DP + segment tree (range max on compressed values)
Time: O(n log m)  Space: O(n + m)
Indices ≥k apart; values must strictly peak/valley alternate.

EN:
    Compress values. Maintain two max segtrees: peaks and valleys already
    finalized at least k steps back. At i, valley = nums[i] + best peak with
    larger value; peak = nums[i] + best valley with smaller value (or alone).
    Insert index i−k before querying i.

UZ:
Qiymatlarni compress qilamiz. Ikki max segtree: kamida k qadam oldin
yozilgan peak/valley. i da valley = nums[i] + kattaroq peak; peak =
nums[i] + kichikroq valley (yoki yolg'iz). So'rovdan oldin i−k ni yozamiz.
"""

from typing import List


class Solution:
    def maxAlternatingSum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        vals = sorted(set(nums))
        mp = {v: i for i, v in enumerate(vals)}
        m = len(vals)
        size = 1
        while size < m:
            size <<= 1
        NEG = -10**18

        def make():
            return [NEG] * (2 * size)

        tree_up = make()
        tree_down = make()

        def upd(tree: list[int], idx: int, val: int) -> None:
            i = idx + size
            if val <= tree[i]:
                return
            tree[i] = val
            i >>= 1
            while i:
                tree[i] = (
                    tree[i << 1]
                    if tree[i << 1] > tree[i << 1 | 1]
                    else tree[i << 1 | 1]
                )
                i >>= 1

        def query(tree: list[int], l: int, r: int) -> int:
            if l > r:
                return NEG
            l += size
            r += size
            res = NEG
            while l <= r:
                if l & 1:
                    if tree[l] > res:
                        res = tree[l]
                    l += 1
                if not (r & 1):
                    if tree[r] > res:
                        res = tree[r]
                    r -= 1
                l >>= 1
                r >>= 1
            return res

        f_down = [0] * n
        f_up = [0] * n
        ans = 0
        for i, x in enumerate(nums):
            if i >= k:
                rj = mp[nums[i - k]]
                upd(tree_down, rj, f_down[i - k])
                upd(tree_up, rj, f_up[i - k])
            r = mp[x]
            q_up = query(tree_up, r + 1, m - 1)
            q_down = query(tree_down, 0, r - 1)
            f_down[i] = x + (0 if q_up < 0 else q_up)
            f_up[i] = x + (0 if q_down < 0 else q_down)
            ans = max(ans, f_down[i], f_up[i])
        return ans
