"""
3910. Count Connected Subgraphs with Even Node Sum
https://leetcode.com/problems/count-connected-subgraphs-with-even-node-sum/

Pattern: Enumerate node subsets and test induced connectivity
Time: O(2^n * n)  Space: O(n)
Count non-empty node subsets whose induced subgraph is connected
and whose node values sum to an even number. n ≤ 13.

EN:
Represent each non-empty subset by a bitmask. Walk the set bits
and add the node values. Skip the subset when that sum is odd.
Otherwise start a search from one node of the subset and follow
only edges whose other end is also in the subset. The subset
counts when the search reaches every node of the subset.

UZ:
Har bir bo'sh bo'lmagan qismto'plamni bit mask bilan ifodalaymiz.
O'rnatilgan bitlarni yurib, tugun qiymatlarini qo'shamiz. Yig'indi
toq bo'lsa, qismto'plamni o'tkazib yuboramiz. Aks holda
qismto'plamdagi bitta tugundan qidiruv boshlaymiz va faqat ikkinchi
uchi ham qismto'plamda bo'lgan qirralardan yuramiz. Qidiruv
qismto'plamning har bir tuguniga yetsa, qismto'plam sanaladi.
"""


class Solution:
    def evenSumSubgraphs(self, nums: list[int], edges: list[list[int]]) -> int:
        n = len(nums)
        adj = [0] * n
        for u, v in edges:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        ans = 0
        for mask in range(1, 1 << n):
            bits = mask
            sm = 0
            while bits:
                lsb = bits & -bits
                i = lsb.bit_length() - 1
                sm += nums[i]
                bits ^= lsb
            if sm % 2:
                continue
            start = mask & -mask
            seen = start
            stack = [start.bit_length() - 1]
            while stack:
                u = stack.pop()
                nbr = adj[u] & mask & ~seen
                while nbr:
                    lsb = nbr & -nbr
                    seen |= lsb
                    stack.append(lsb.bit_length() - 1)
                    nbr ^= lsb
            if seen == mask:
                ans += 1
        return ans
