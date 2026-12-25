"""
3605. Minimum Stability Factor of Array
https://leetcode.com/problems/minimum-stability-factor-of-array/

Pattern: Sparse-table GCD checks with a binary search on the answer
Time: O(n log n)  Space: O(n log n)
A subarray is stable when the GCD of its values is at least 2. At most
maxC values may be changed. Return the smallest stability factor that
can remain, where the stability factor is the longest stable subarray.
n ≤ 1e5.

EN:
If every value greater than 1 can be changed, the answer is 0, because
a 1 shares no common factor of 2 or more with anything. Otherwise a
sparse table stores the GCD of every power-of-two range. For a candidate
limit, a window one longer than that limit is checked. Each still
uncovered window whose GCD is at least 2 is broken by changing its right
end, which also covers every later window that still contains that
index. If those changes exceed maxC, the candidate is too small.
Binary search returns the smallest feasible limit.

UZ:
Birdan katta har bir qiymatni o'zgartirish mumkin bo'lsa, javob 0,
chunki 1 hech narsa bilan 2 yoki undan katta umumiy bo'luvchiga ega
emas. Aks holda siyrak jadval har bir ikki darajali oraliqning
EKUBini saqlaydi. Nomzod chegara uchun undan bir uzunroq oyna
tekshiriladi. Hali qoplanmagan va EKUBi kamida 2 bo'lgan har bir oyna
o'ng uchini o'zgartirish bilan buziladi; bu shu indeksni o'z ichiga
olgan keyingi oynalarni ham qoplaydi. Bu o'zgarishlar maxC dan oshsa,
nomzod juda kichik. Ikkilik qidiruv eng kichik yaroqli chegarani
qaytaradi.
"""


class Solution:
    def minStable(self, nums: list[int], maxC: int) -> int:
        import math

        n = len(nums)
        if sum(1 for x in nums if x != 1) <= maxC:
            return 0

        lg = [0] * (n + 1)
        for i in range(2, n + 1):
            lg[i] = lg[i // 2] + 1
        st = [nums[:]]
        k = 1
        while (1 << k) <= n:
            prev = st[-1]
            span = 1 << (k - 1)
            cur_len = n - (1 << k) + 1
            cur = [0] * cur_len
            for i in range(cur_len):
                cur[i] = math.gcd(prev[i], prev[i + span])
            st.append(cur)
            k += 1

        def rgcd(l: int, r: int) -> int:
            j = lg[r - l + 1]
            return math.gcd(st[j][l], st[j][r - (1 << j) + 1])

        def need(limit: int) -> int:
            width = limit + 1
            if width > n:
                return 0
            mods = 0
            last = -1
            for start in range(n - width + 1):
                if last >= start:
                    continue
                if rgcd(start, start + width - 1) >= 2:
                    last = start + width - 1
                    mods += 1
                    if mods > maxC:
                        return mods
            return mods

        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if need(mid) <= maxC:
                hi = mid
            else:
                lo = mid + 1
        return lo
