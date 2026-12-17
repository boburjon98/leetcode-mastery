"""
3845. Maximum Subarray XOR with Bounded Range
https://leetcode.com/problems/maximum-subarray-xor-with-bounded-range/

Pattern: Sliding max−min window + binary XOR trie
Time: O(n · 15)  Space: O(n)
Max subarray XOR among windows with max−min ≤ k.

EN:
    Prefix XOR turns subarray XOR into px[r+1]^px[l]. Keep a window where
    max−min ≤ k via monotonic deques; a count-trie of prefixes inside the
    window answers the best opposite-bit XOR for each right end.

UZ:
Prefiks XOR bilan subarray = px[r+1]^px[l]. max−min ≤ k oynani monotonic
deque bilan saqlaymiz; oynadagi prefikslar trie si har o'ng uchun eng yaxshi
teskari-bit XOR ni beradi.
"""

from collections import deque
from typing import List, Optional


class Solution:
    def maxXor(self, nums: List[int], k: int) -> int:
        n = len(nums)
        BITS = 14
        px = [0] * (n + 1)
        for i, x in enumerate(nums):
            px[i + 1] = px[i] ^ x

        def new_node() -> list:
            return [None, None, 0]

        root = new_node()

        def insert(val: int) -> None:
            node = root
            node[2] += 1
            for b in range(BITS, -1, -1):
                bit = (val >> b) & 1
                if node[bit] is None:
                    node[bit] = new_node()
                node = node[bit]
                node[2] += 1

        def remove(val: int) -> None:
            node = root
            node[2] -= 1
            for b in range(BITS, -1, -1):
                bit = (val >> b) & 1
                node = node[bit]
                node[2] -= 1

        def query(val: int) -> int:
            if root[2] == 0:
                return 0
            node = root
            ans = 0
            for b in range(BITS, -1, -1):
                bit = (val >> b) & 1
                want = 1 - bit
                child: Optional[list] = node[want]
                if child is not None and child[2] > 0:
                    ans |= 1 << b
                    node = child
                else:
                    node = node[bit]
            return ans

        maxq: deque[int] = deque()
        minq: deque[int] = deque()
        left = 0
        ans = 0
        insert(px[0])
        for right, x in enumerate(nums):
            while maxq and nums[maxq[-1]] <= x:
                maxq.pop()
            while minq and nums[minq[-1]] >= x:
                minq.pop()
            maxq.append(right)
            minq.append(right)
            while nums[maxq[0]] - nums[minq[0]] > k:
                if maxq[0] == left:
                    maxq.popleft()
                if minq[0] == left:
                    minq.popleft()
                remove(px[left])
                left += 1
            ans = max(ans, query(px[right + 1]))
            insert(px[right + 1])
        return ans
