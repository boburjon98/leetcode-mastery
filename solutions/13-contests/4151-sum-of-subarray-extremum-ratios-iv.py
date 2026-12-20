"""
4151. Sum of Subarray Extremum Ratios IV
https://leetcode.com/problems/sum-of-subarray-extremum-ratios-iv/

Pattern: Minimum spans plus offline Fenwick counts of large maxima
Time: O((n + V log V) log n)  Space: O(n + V)
Values are distinct. For each subarray, add floor(maximum / minimum).
n and values can be large, so every subarray cannot be scanned.

EN:
Each index is the minimum of the subarrays between the previous
smaller value and the next smaller value. Every such subarray
contributes at least 1. It contributes one more for every multiple
t * minimum that the maximum still reaches. Those extra thresholds
are stored as queries at limit t * minimum - 1. Sweeping the limit
downward, a Fenwick tree marks positions whose value is already above
the limit. For a queried minimum, the nearest marked positions on
both sides cut away the subarrays whose maximum is still at most the
limit. The rest of that minimum's subarrays receive the extra 1.

UZ:
Har bir indeks, oldingi kichikroq qiymat va keyingi kichikroq qiymat
orasidagi qism massivlarning minimumidir. Bunday har bir qism massiv
kamida 1 qo'shadi. Maksimum hali yetadigan har bir t * minimum
karrali uchun yana 1 qo'shiladi. Bu qo'shimcha chegaralar
t * minimum - 1 limitidagi so'rovlar sifatida saqlanadi. Limit
pastga qarab yurilganda, Fenwick daraxti qiymati limitdan allaqachon
katta pozitsiyalarni belgilaydi. So'ralgan minimum uchun ikkala
tomondagi eng yaqin belgilangan pozitsiyalar maksimumi hali limitdan
oshmagan qism massivlarni kesib tashlaydi. Shu minimumning qolgan
qism massivlari qo'shimcha 1 oladi.
"""


class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        pelunaviro = nums
        nums = pelunaviro
        n = len(nums)

        left = [-1] * n
        stack = []
        for i, v in enumerate(nums):
            while stack and nums[stack[-1]] > v:
                stack.pop()
            left[i] = stack[-1] if stack else -1
            stack.append(i)

        right = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            v = nums[i]
            while stack and nums[stack[-1]] > v:
                stack.pop()
            right[i] = stack[-1] if stack else n
            stack.append(i)

        max_a = max(nums)
        pos = [-1] * (max_a + 1)
        for i, v in enumerate(nums):
            pos[v] = i

        queries = [[] for _ in range(max_a)]
        ks = [0] * n
        tot = [0] * n
        for i, v in enumerate(nums):
            tot[i] = (i - left[i]) * (right[i] - i)
            k = max_a // v
            ks[i] = k
            for t in range(2, k + 1):
                queries[t * v - 1].append(i)

        bit = [0] * (n + 1)

        def add(i: int) -> None:
            i += 1
            while i <= n:
                bit[i] += 1
                i += i & -i

        def pref(i: int) -> int:
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        def kth(k: int) -> int:
            idx = 0
            step = 1 << n.bit_length()
            while step:
                nxt = idx + step
                if nxt <= n and bit[nxt] < k:
                    k -= bit[nxt]
                    idx = nxt
                step >>= 1
            return idx

        ans = sum(tot)
        for lim in range(max_a - 1, 0, -1):
            blocked = pos[lim + 1]
            if blocked != -1:
                add(blocked)
            for i in queries[lim]:
                left_blocked = pref(i)
                if left_blocked:
                    mark_l = kth(left_blocked)
                else:
                    mark_l = -1
                if pref(n) == pref(i + 1):
                    mark_r = n
                else:
                    mark_r = kth(pref(i + 1) + 1)
                bad_l = max(left[i], mark_l)
                bad_r = min(right[i], mark_r)
                bad = (i - bad_l) * (bad_r - i)
                ans += tot[i] - bad
        return ans
