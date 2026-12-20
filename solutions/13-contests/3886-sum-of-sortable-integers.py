"""
3886. Sum of Sortable Integers
https://leetcode.com/problems/sum-of-sortable-integers/

Pattern: Check each divisor by rotating fixed blocks onto the sorted array
Time: O(n * d(n))  Space: O(n)
k is sortable when k divides n and every consecutive block of length
k can be cyclically rotated so the whole array becomes sorted.
Return the sum of all sortable k. n ≤ 1e5.

EN:
The sorted target is unique, so each block of length k must become
exactly the matching slice of that target. A block can do that only
when it is already a rotation of the slice: it is non-decreasing, or
it has one drop and the suffix followed by the prefix matches the
slice. Every divisor whose blocks all pass is added to the answer.

UZ:
Tartiblangan nishon yagona, shuning uchun k uzunlikdagi har bir blok
shu nishonning mos bo'lagiga aylanishi kerak. Blok buni faqat
bo'lakning aylanishi bo'lsa qila oladi: u kamaymaydigan, yoki bitta
tushishi bor va suffiks keyin prefiks bo'lakka teng. Barcha bloklari
o'tgan har bir bo'luvchi javobga qo'shiladi.
"""

class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        target = sorted(nums)
        divs = []
        i = 1
        while i * i <= n:
            if n % i == 0:
                divs.append(i)
                if i * i != n:
                    divs.append(n // i)
            i += 1

        def block_ok(start: int, k: int) -> bool:
            b = nums[start:start + k]
            t = target[start:start + k]
            if k == 1:
                return b == t
            drops = []
            for i in range(k - 1):
                if b[i] > b[i + 1]:
                    drops.append(i)
                    if len(drops) > 1:
                        return False
            if not drops:
                return b == t
            cut = drops[0] + 1
            return b[cut:] + b[:cut] == t

        ans = 0
        for k in divs:
            ok = True
            for start in range(0, n, k):
                if not block_ok(start, k):
                    ok = False
                    break
            if ok:
                ans += k
        return ans
