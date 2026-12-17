"""
4033. Valid K-Unique Subarrays I
https://leetcode.com/problems/valid-k-unique-subarrays-i/

Pattern: Mo's algorithm (offline range queries)
Time: O((n+q) √n)  Space: O(n+q)
Valid ⇔ exactly k distinct values, each with even frequency.

EN:
    Compress values. Maintain window freq, distinct count, and how many
    values currently have odd freq. Mo-sort queries by block / zigzag R;
    expand/shrink with add/remove. Answer true iff distinct==k and odd==0.

UZ:
Qiymatlarni compress qilamiz. Oyna freq, distinct va toq chastotali
qiymatlar sonini saqlaymiz. So'rovlarni blok / zigzag R bo'yicha Mo-sort;
add/remove bilan kengaytiramiz/qisqartiramiz. Javob: distinct==k va odd==0.
"""

from typing import List


class Solution:
    def validSubarrays(
        self, nums: List[int], k: int, queries: List[List[int]]
    ) -> List[bool]:
        n = len(nums)
        vals = sorted(set(nums))
        mp = {v: i for i, v in enumerate(vals)}
        a = [mp[x] for x in nums]
        m = len(vals)
        q = len(queries)
        B = int(n**0.5) + 1
        order = sorted(
            range(q),
            key=lambda i: (
                queries[i][0] // B,
                queries[i][1]
                if (queries[i][0] // B) % 2 == 0
                else -queries[i][1],
            ),
        )
        freq = [0] * m
        distinct = 0
        odd = 0

        def add(i: int) -> None:
            nonlocal distinct, odd
            v = a[i]
            if freq[v] == 0:
                distinct += 1
            if freq[v] % 2 == 0:
                odd += 1
            else:
                odd -= 1
            freq[v] += 1

        def remove(i: int) -> None:
            nonlocal distinct, odd
            v = a[i]
            freq[v] -= 1
            if freq[v] % 2 == 0:
                odd -= 1
            else:
                odd += 1
            if freq[v] == 0:
                distinct -= 1

        ans = [False] * q
        L, R = 0, -1
        for qi in order:
            l, r = queries[qi]
            while L > l:
                L -= 1
                add(L)
            while R < r:
                R += 1
                add(R)
            while L < l:
                remove(L)
                L += 1
            while R > r:
                remove(R)
                R -= 1
            ans[qi] = distinct == k and odd == 0
        return ans
