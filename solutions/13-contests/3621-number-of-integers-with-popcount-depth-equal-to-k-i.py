"""
3621. Number of Integers With Popcount-Depth Equal to K I
https://leetcode.com/problems/number-of-integers-with-popcount-depth-equal-to-k-i/

Pattern: Binary digit DP on popcount depth
Time: O(B^2)  Space: O(B^2)
Popcount-depth is how many times x is replaced by its bit count before
it becomes 1. Count integers in [1, n] whose depth equals k.
n ≤ 1e15, k ≤ 5, so n has at most 50 bits.

EN:
Depth 0 belongs only to 1, so k = 0 returns 1 whenever n is at least 1.
For every other x, one popcount produces a value c between 1 and 50,
and the remaining depth is the depth of c. Precompute that depth for
every feasible popcount, then mark the popcounts whose depth is k - 1.
A binary digit DP walks the bits of n and counts integers in [0, n]
with a marked popcount. The integer 0 has popcount 0 and is never
marked. For k = 1 the marked popcount is 1, which also counts 1
itself; subtract that one because 1 has depth 0, not 1.

UZ:
0 chuqurlik faqat 1 ga tegishli, shuning uchun k = 0 bo'lsa va n kamida
1 bo'lsa, 1 qaytariladi. Boshqa har bir x uchun bitta popcount 1 dan
50 gacha c qiymatini beradi, qolgan chuqurlik esa c ning chuqurligidir.
Har bir mumkin bo'lgan popcount chuqurligini oldindan hisoblaymiz,
keyin chuqurligi k - 1 bo'lgan popcountlarni belgilaymiz. Ikkilik
raqam DP n ning bitlarini yurib, [0, n] oralig'ida belgilangan
popcountga ega butun sonlarni sanaydi. 0 sonining popcounti 0 va u
hech qachon belgilanmaydi. k = 1 da belgilangan popcount 1 bo'lib,
1 ning o'zini ham sanaydi; 1 ning chuqurligi 1 emas, 0 bo'lgani uchun
shu bittani ayiramiz.
"""


class Solution:
    def popcountDepth(self, n: int, k: int) -> int:
        depth = [0] * 64
        for v in range(2, 64):
            depth[v] = 1 + depth[v.bit_count()]
        depth[1] = 0

        if k == 0:
            return 1 if n >= 1 else 0

        good = [False] * 64
        for c in range(1, 64):
            if depth[c] == k - 1:
                good[c] = True

        bits = bin(n)[2:]
        m = len(bits)
        memo = {}

        def dp(i, tight, cnt):
            if i == m:
                return 1 if good[cnt] else 0
            key = (i, tight, cnt)
            if key in memo:
                return memo[key]
            limit = int(bits[i]) if tight else 1
            res = 0
            for b in range(limit + 1):
                res += dp(i + 1, tight and b == limit, cnt + b)
            memo[key] = res
            return res

        ans = dp(0, True, 0)
        # x = 1 has depth 0, and popcount 1 has depth[1]=0, so if k-1==0, good[1] is True.
        # depth[1]=0, so k=1 includes numbers with popcount 1 except x=1 itself, because x=1 has depth 0.
        # Our DP counts all x in [0,n] with popcount c and depth[c]==k-1.
        # For k=1, depth[c]==0 means c==1. That counts powers of two including 1. Subtract 1 because depth(1)=0 != 1.
        if k == 1 and n >= 1:
            ans -= 1
        # exclude 0 which has popcount 0 and good[0] is False anyway
        return ans
