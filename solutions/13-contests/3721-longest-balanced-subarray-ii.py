"""
3721. Longest Balanced Subarray II
https://leetcode.com/problems/longest-balanced-subarray-ii/

Pattern: Lazy segment tree over start balances
Time: O(n log n)  Space: O(n)
Find the longest subarray whose distinct even count equals its
distinct odd count. n ≤ 1e5, so a quadratic scan is too slow.

EN:
For the current right end, store at each start index the difference
between distinct even values and distinct odd values in that suffix.
A value is new only for starts after its previous occurrence, so
moving the right end adds +1 or -1 on one range of starts. A lazy
segment tree keeps the minimum and maximum of those differences.
The leftmost start whose difference is 0 gives the longest balanced
subarray ending at this right end, because every earlier start is
not balanced. Taking the maximum over all right ends gives the answer.

UZ:
Joriy o'ng chegara uchun har boshlanish indeksida shu suffiksdagi
turli juft qiymatlar va turli toq qiymatlar farqini saqlaymiz. Qiymat
faqat oldingi uchrashidan keyingi boshlanishlar uchun yangi, shuning
uchun o'ng chegarani siljitish boshlanishlarning bitta oralig'iga
+1 yoki -1 qo'shadi. Lazy segment daraxti shu farqlarning minimum
va maksimumini saqlaydi. Farqi 0 bo'lgan eng chap boshlanish shu
o'ng chegarada tugaydigan eng uzun muvozanatli qism massivni beradi,
chunki undan oldingi har boshlanish muvozanatsiz. Barcha o'ng
chegaralar bo'yicha maksimum javob bo'ladi.
"""


class Solution:
    def longestBalanced(self, nums: list[int]) -> int:
        n = len(nums)
        size = 1
        while size < n:
            size <<= 1
        mn = [0] * (2 * size)
        mx = [0] * (2 * size)
        lazy = [0] * (2 * size)

        def apply(i, d):
            mn[i] += d
            mx[i] += d
            lazy[i] += d

        def push(i):
            if lazy[i]:
                apply(i * 2, lazy[i])
                apply(i * 2 + 1, lazy[i])
                lazy[i] = 0

        def pull(i):
            mn[i] = mn[i * 2] if mn[i * 2] < mn[i * 2 + 1] else mn[i * 2 + 1]
            mx[i] = mx[i * 2] if mx[i * 2] > mx[i * 2 + 1] else mx[i * 2 + 1]

        def add(ql, qr, d, i=1, l=0, r=size - 1):
            if qr < l or r < ql:
                return
            if ql <= l and r <= qr:
                apply(i, d)
                return
            push(i)
            m = (l + r) // 2
            add(ql, qr, d, i * 2, l, m)
            add(ql, qr, d, i * 2 + 1, m + 1, r)
            pull(i)

        def first(ql, qr, i=1, l=0, r=size - 1):
            if qr < l or r < ql or mn[i] > 0 or mx[i] < 0:
                return -1
            if l == r:
                return l
            push(i)
            m = (l + r) // 2
            res = first(ql, qr, i * 2, l, m)
            if res != -1:
                return res
            return first(ql, qr, i * 2 + 1, m + 1, r)

        last = {}
        ans = 0
        for r, x in enumerate(nums):
            prev = last.get(x, -1)
            add(prev + 1, r, 1 if x % 2 == 0 else -1)
            last[x] = r
            left = first(0, r)
            if left != -1:
                ans = max(ans, r - left + 1)
        return ans
