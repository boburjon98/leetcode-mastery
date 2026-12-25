"""
3748. Count Stable Subarrays
https://leetcode.com/problems/count-stable-subarrays/

Pattern: Non-decreasing runs and offline Fenwick queries
Time: O((n + q) log n)  Space: O(n + q)
A stable subarray has no inversion, so it is non-decreasing. n, q ≤ 1e5.

EN:
Let run[i] be the leftmost index of the non-decreasing run that ends at
i. Every stable subarray ending at i starts somewhere in [run[i], i],
so there are i - run[i] + 1 of them. Inside a query [l, r], an end j
can use that full count only when run[j] >= l. Otherwise the query
cuts the run, and the stable starts are only [l, j], which contributes
j - l + 1.

Process queries from smallest left endpoint to largest. Two Fenwick
trees start with every index active, storing run[i] and a count of 1.
Before answering a query with left l, deactivate every index whose run
start is strictly less than l: those ends are clipped by this left
border, and they stay clipped for every later query. For the current
query, active ends contribute j - run[j] + 1 and inactive ends
contribute j - l + 1. The sum of (j + 1) over [l, r] is arithmetic, so
the answer is that sum minus the active run starts minus l times the
inactive count. Each index is deactivated once, and each query does two
Fenwick range sums.

UZ:
run[i] — i da tugaydigan kamaymaydigan yugurishning eng chap indeksi.
i da tugaydigan har bir barqaror qismmassiv [run[i], i] ichida
boshlanadi, shuning uchun ularning soni i - run[i] + 1. [l, r]
so'rovida j uchi bu to'liq sonni faqat run[j] >= l bo'lganda oladi.
Aks holda so'rov yugurishni kesadi va barqaror boshlanishlar faqat
[l, j] bo'lib, hissa j - l + 1 ga teng.

So'rovlarni chap chegarasi o'sish tartibida ko'rib chiqamiz. Ikki
Fenwick daraxti boshida har indeksni faol saqlaydi: run[i] va 1 soni.
Chap chegarasi l bo'lgan so'rovdan oldin run boshi l dan kichik
indekslarni o'chiramiz: bu uchlar shu chap chegara bilan kesilgan va
keyingi so'rovlarda ham kesilgan qoladi. Joriy so'rovda faol uchlar
j - run[j] + 1, nofaol uchlar j - l + 1 hissa qo'shadi. [l, r]
bo'yicha (j + 1) yig'indisi arifmetik, shuning uchun javob shu
yig'indidan faol run boshlarini va nofaollar sonining l ga
ko'paytmasini ayirish. Har indeks bir marta o'chadi, har so'rov ikki
Fenwick oraliq yig'indisini oladi.
"""


class Solution:
    def countStableSubarrays(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        run = [0] * n
        for i in range(1, n):
            run[i] = run[i - 1] if nums[i] >= nums[i - 1] else i

        by = [[] for _ in range(n)]
        for i, v in enumerate(run):
            by[v].append(i)

        class Fenwick:
            def __init__(self, size: int):
                self.n = size
                self.bit = [0] * (size + 1)

            def add(self, i: int, v: int) -> None:
                i += 1
                while i <= self.n:
                    self.bit[i] += v
                    i += i & -i

            def pref(self, i: int) -> int:
                if i < 0:
                    return 0
                i += 1
                s = 0
                while i:
                    s += self.bit[i]
                    i -= i & -i
                return s

            def range(self, l: int, r: int) -> int:
                if l > r:
                    return 0
                return self.pref(r) - self.pref(l - 1)

        fw_sum = Fenwick(n)
        fw_cnt = Fenwick(n)
        for i in range(n):
            fw_sum.add(i, run[i])
            fw_cnt.add(i, 1)

        q = len(queries)
        order = sorted(range(q), key=lambda i: queries[i][0])
        ans = [0] * q
        cur = 0
        for idx in order:
            l, r = queries[idx]
            while cur < l:
                for j in by[cur]:
                    fw_sum.add(j, -run[j])
                    fw_cnt.add(j, -1)
                cur += 1
            length = r - l + 1
            active_cnt = fw_cnt.range(l, r)
            active_sum = fw_sum.range(l, r)
            inactive = length - active_cnt
            total = (l + r) * length // 2 + length
            ans[idx] = total - active_sum - inactive * l
        return ans
