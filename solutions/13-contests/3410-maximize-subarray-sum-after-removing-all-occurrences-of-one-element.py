"""
3410. Maximize Subarray Sum After Removing All Occurrences of One Element
https://leetcode.com/problems/maximize-subarray-sum-after-removing-all-occurrences-of-one-element/

Pattern: Segment tree Kadane, then join the gaps of one value
Time: O(n log n)  Space: O(n)
Optionally delete every occurrence of one value, as long as
the array stays non-empty, then take the maximum subarray
sum of the result. Return the best such sum. n ≤ 1e5.

EN:
Build a segment tree whose node stores the range sum, the
best prefix, the best suffix, and the best subarray sum.
Those four values merge in constant time, so any contiguous
range can be summarized in logarithmic time. The answer
without a deletion is the best subarray of the whole array.
To delete every occurrence of one value, split the array
into the pieces that remain between those occurrences and
merge the piece summaries from left to right. The merged
best is the maximum subarray sum after those deletions,
because a subarray of the compacted array is exactly a
sequence of whole pieces plus a suffix and a prefix.
Repeat this for every distinct value that does not fill
the array, and keep the largest sum.

UZ:
Har bir tugunda oraliq yig'indisi, eng yaxshi prefiks, eng
yaxshi suffiks va eng yaxshi qismmassiv yig'indisini
saqlaydigan segment daraxti quramiz. Bu to'rt qiymat
o'zgarmas vaqtda birlashadi, shuning uchun istalgan uzluksiz
oraliq logarifmik vaqtda umumlashtiriladi. O'chirishsiz
javob butun massivning eng yaxshi qismmassividir. Bitta
qiymatning barcha uchrashlarini o'chirish uchun massivni
shu uchrashlar orasida qoladigan bo'laklarga ajratamiz va
bo'lak xulosalarini chapdan o'ngga birlashtiramiz.
Birlashtirilgan eng yaxshi qiymat shu o'chirishlardan
keyingi maksimal qismmassiv yig'indisidir, chunki
zichlashtirilgan massiv qismmassivi butun bo'laklar hamda
suffiks va prefiksdan iborat. Massivni to'ldirmaydigan har
bir farqli qiymat uchun shuni takrorlaymiz va eng katta
yig'indini saqlaymiz.
"""

from collections import defaultdict
from typing import List


class Solution:
    def maxSubarraySum(self, nums: List[int]) -> int:
        n = len(nums)
        NEG = -10**18

        size = 1
        while size < n:
            size *= 2
        # node: sum, pref, suff, best
        tree_sum = [0] * (2 * size)
        tree_pref = [NEG] * (2 * size)
        tree_suff = [NEG] * (2 * size)
        tree_best = [NEG] * (2 * size)
        for i, v in enumerate(nums):
            p = size + i
            tree_sum[p] = v
            tree_pref[p] = v
            tree_suff[p] = v
            tree_best[p] = v
        for p in range(size - 1, 0, -1):
            l, r = p * 2, p * 2 + 1
            tree_sum[p] = tree_sum[l] + tree_sum[r]
            tree_pref[p] = max(tree_pref[l], tree_sum[l] + tree_pref[r])
            tree_suff[p] = max(tree_suff[r], tree_sum[r] + tree_suff[l])
            tree_best[p] = max(tree_best[l], tree_best[r], tree_suff[l] + tree_pref[r])

        def merge(a, b):
            if a is None:
                return b
            if b is None:
                return a
            return (
                a[0] + b[0],
                max(a[1], a[0] + b[1]),
                max(b[2], b[0] + a[2]),
                max(a[3], b[3], a[2] + b[1]),
            )

        def query(l, r):
            # inclusive l, exclusive r
            if l >= r:
                return None
            l += size
            r += size
            left = None
            right = None
            while l < r:
                if l & 1:
                    left = merge(
                        left,
                        (tree_sum[l], tree_pref[l], tree_suff[l], tree_best[l]),
                    )
                    l += 1
                if r & 1:
                    r -= 1
                    right = merge(
                        (tree_sum[r], tree_pref[r], tree_suff[r], tree_best[r]),
                        right,
                    )
                l //= 2
                r //= 2
            return merge(left, right)

        ans = query(0, n)[3]
        pos = defaultdict(list)
        for i, v in enumerate(nums):
            pos[v].append(i)
        for v, idxs in pos.items():
            if len(idxs) == n:
                continue
            acc = None
            prev = 0
            for idx in idxs + [n]:
                acc = merge(acc, query(prev, idx))
                prev = idx + 1
            ans = max(ans, acc[3])
        return ans
