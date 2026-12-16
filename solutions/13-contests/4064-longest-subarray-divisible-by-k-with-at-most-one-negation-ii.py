"""
4064. Longest Subarray Divisible by K with At Most One Negation II
https://leetcode.com/problems/longest-subarray-divisible-by-k-with-at-most-one-negation-ii/

Pattern: Prefix residues + earliest left ends (O(n + k^2))
Time: O(n + k^2)  Space: O(k)
k <= 3000, n <= 1e5

EN:
p[i] = prefix sum mod k. Subarray L..R is divisible iff p[R+1] ≡ p[L].
Negating nums[t]=x shifts the sum by -2x, so p[R+1] ≡ p[L] + 2(x mod k).
Keep first[q] = earliest prefix index with residue q. Scan right end i; for
negation residue a = nums[i]%k, push every left residue q with first[q]<=i
onto target (q+2a)%k once (pointer per a). best[s] = earliest left for right
residue s (initially first[s] covers the no-negation case). Answer is max
(i+1 - best[p[i+1]]).

UZ:
p[i] — prefiks yig'indi mod k. L..R bo'linadi ↔ p[R+1] ≡ p[L]. nums[t]=x ni
inkor qilish summani -2x ga siljitadi → p[R+1] ≡ p[L] + 2(x mod k).
first[q] — q qoldiqli eng erta prefiks. O'ng i ni skan qilamiz; a=nums[i]%k
uchun first[q]<=i bo'lgan har q ni (q+2a)%k ga bir marta yozamiz (a bo'yicha
ko'rsatgich). best[s] — o'ng qoldiq s uchun eng erta chap (boshida first[s]
— inkor yo'q holat). Javob max(i+1 - best[p[i+1]]).
"""

from typing import List


class Solution:
    def longestSubarray(self, nums: List[int], k: int) -> int:
        n = len(nums)
        p = [0] * (n + 1)
        for i, x in enumerate(nums):
            p[i + 1] = (p[i] + x) % k

        first = [-1] * k
        for i in range(n + 1):
            if first[p[i]] < 0:
                first[p[i]] = i

        order = sorted((q for q in range(k) if first[q] >= 0), key=lambda q: first[q])
        pos = [0] * k
        best = [x if x >= 0 else n + 1 for x in first]
        ans = 0

        for i, x in enumerate(nums):
            a = x % k
            while pos[a] < len(order) and first[order[pos[a]]] <= i:
                q = order[pos[a]]
                pos[a] += 1
                t = (q + 2 * a) % k
                best[t] = min(best[t], first[q])
            s = p[i + 1]
            if best[s] <= n:
                ans = max(ans, i + 1 - best[s])
        return ans
