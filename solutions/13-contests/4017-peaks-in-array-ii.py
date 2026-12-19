"""
4017. Peaks in Array II
https://leetcode.com/problems/peaks-in-array-ii/

Pattern: Segment tree on peak positions (gap → subarray counts)
Time: O((n + q) log n)  Space: O(n)

EN:
    A subarray [l,r] is a peak subarray iff some strict peak lies in (l,r).
    Point updates flip at most three peak flags. Store in each segtree node:
    peak count, leftmost/rightmost peak, and sum of C(gap)=gap*(gap-1)/2 between
    consecutive peaks. Query peaks in (L,R); answer is C(R−L) minus the empty
    gaps at the ends and between peaks (no-peak subarrays of length ≥ 3).

UZ:
[l,r] peak-subarray ⟺ (l,r) ichida qat'iy peak bor. Nuqta update eng ko'pi
bilan uchta peak bayrog'ini o'zgartiradi. Segtree tugunida: peak soni, eng
chap/o'ng peak, ketma-ket peaklar orasidagi C(gap)=gap*(gap-1)/2 yig'indisi.
(L,R) dagi peaklarni so'raymiz; javob = C(R−L) − (uchlar + oradagi bo'sh
gaplar) — peak yo'q, uzunligi ≥ 3 subarraylar.
"""

from typing import List


class Node:
    __slots__ = ("cnt", "left", "right", "diff2")

    def __init__(self, cnt: int = 0, left: int = -1, right: int = -1, diff2: int = 0):
        self.cnt = cnt
        self.left = left
        self.right = right
        self.diff2 = diff2


def _count(n: int) -> int:
    return n * (n - 1) // 2


def _merge(a: Node, b: Node) -> Node:
    if a.cnt == 0:
        return Node(b.cnt, b.left, b.right, b.diff2)
    if b.cnt == 0:
        return Node(a.cnt, a.left, a.right, a.diff2)
    return Node(
        a.cnt + b.cnt,
        a.left,
        b.right,
        a.diff2 + b.diff2 + _count(b.left - a.right),
    )


class Solution:
    def countOfPeaks(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        size = 1
        while size < n:
            size <<= 1
        tree = [Node() for _ in range(2 * size)]

        def is_peak(i: int) -> bool:
            return 0 < i < n - 1 and nums[i - 1] < nums[i] > nums[i + 1]

        def set_leaf(i: int, peak: bool) -> None:
            node = tree[size + i]
            if peak:
                node.cnt = 1
                node.left = node.right = i
                node.diff2 = 0
            else:
                node.cnt = 0
                node.left = node.right = -1
                node.diff2 = 0

        def pull(i: int) -> None:
            tree[i] = _merge(tree[i << 1], tree[i << 1 | 1])

        def update_idx(i: int) -> None:
            set_leaf(i, is_peak(i))
            j = (size + i) >> 1
            while j:
                pull(j)
                j >>= 1

        for i in range(n):
            set_leaf(i, is_peak(i))
        for i in range(size - 1, 0, -1):
            pull(i)

        def query(l: int, r: int) -> Node:
            if l > r:
                return Node()
            l += size
            r += size
            left_acc = Node()
            right_acc = Node()
            while l <= r:
                if l & 1:
                    left_acc = _merge(left_acc, tree[l])
                    l += 1
                if not (r & 1):
                    right_acc = _merge(tree[r], right_acc)
                    r -= 1
                l >>= 1
                r >>= 1
            return _merge(left_acc, right_acc)

        result: List[int] = []
        for q in queries:
            if q[0] == 1:
                l, r = q[1], q[2]
                node = query(l + 1, r - 1)
                if node.cnt == 0:
                    result.append(0)
                else:
                    result.append(
                        _count(r - l)
                        - (
                            _count(node.left - l)
                            + node.diff2
                            + _count(r - node.right)
                        )
                    )
            else:
                nums[q[1]] = q[2]
                for i in range(q[1] - 1, q[1] + 2):
                    if 0 <= i < n:
                        update_idx(i)
        return result
