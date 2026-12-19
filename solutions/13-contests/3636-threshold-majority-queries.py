"""
3636. Threshold Majority Queries
https://leetcode.com/problems/threshold-majority-queries/

Pattern: Mo window with frequency masks and lazy heaps
Time: O((n + q) sqrt(n) + q log n)  Space: O(n + q)
Each query asks for the most frequent value in a subarray among
values that appear at least the given threshold times, breaking
ties by the smaller value. n ≤ 1e4 and q ≤ 5e4.

EN:
Compress the values and answer queries in Mo order so the active
window moves only a short distance between consecutive queries.
Adding or removing an index updates that value's frequency and a
bitmask of frequencies that currently occur. The highest set bit
in those masks is the mode frequency of the window. If it is below
the query threshold, the answer is -1. Otherwise a min-heap for
that frequency yields the smallest compressed id; stale heap tops
are discarded until the stored frequency matches. The original
value of that id is the query answer.

UZ:
Qiymatlarni siqamiz va so'rovlarga Mo tartibida javob beramiz,
shunda faol oyna ketma-ket so'rovlar orasida kam siljiydi. Indeks
qo'shish yoki olib tashlash shu qiymat chastotasini va hozir
uchraydigan chastotalar bitmaskasini yangilaydi. Bu maskalardagi
eng yuqori o'rnatilgan bit oynaning moda chastotasidir. U so'rov
chegarasidan past bo'lsa, javob -1. Aks holda shu chastota uchun
min-uyum eng kichik siqilgan id ni beradi; saqlangan chastota mos
kelguncha eskirgan uyum tepalari tashlanadi. Shu id ning asl
qiymati so'rov javobidir.
"""


class Solution:
    def subarrayMajority(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        import heapq

        n = len(nums)
        qn = len(queries)
        order = sorted(set(nums))
        comp = {v: i for i, v in enumerate(order)}
        arr = [comp[x] for x in nums]

        block = max(1, int(n / max(1.0, qn ** 0.5)))
        qs = list(range(qn))
        qs.sort(key=lambda i: (queries[i][0] // block, queries[i][1] if (queries[i][0] // block) % 2 == 0 else -queries[i][1]))

        freq = [0] * len(order)
        # frequency presence bitmasks, 32 frequencies per word
        words = (n >> 5) + 2
        mask = [0] * words
        cnt = [0] * (n + 2)
        heaps = [[] for _ in range(n + 2)]
        ans = [-1] * qn
        L = 0
        R = -1

        def add_freq(f):
            cnt[f] += 1
            if cnt[f] == 1:
                mask[f >> 5] |= 1 << (f & 31)

        def del_freq(f):
            cnt[f] -= 1
            if cnt[f] == 0:
                mask[f >> 5] &= ~(1 << (f & 31))

        def add(idx):
            v = arr[idx]
            f = freq[v]
            if f:
                del_freq(f)
            f += 1
            freq[v] = f
            add_freq(f)
            heapq.heappush(heaps[f], v)

        def remove(idx):
            v = arr[idx]
            f = freq[v]
            del_freq(f)
            f -= 1
            freq[v] = f
            if f:
                add_freq(f)
                heapq.heappush(heaps[f], v)

        def mode_freq():
            for w in range(words - 1, -1, -1):
                if mask[w]:
                    return (w << 5) + mask[w].bit_length() - 1
            return 0

        for qi in qs:
            ql, qr, threshold = queries[qi]
            while L > ql:
                L -= 1
                add(L)
            while R < qr:
                R += 1
                add(R)
            while L < ql:
                remove(L)
                L += 1
            while R > qr:
                remove(R)
                R -= 1
            mf = mode_freq()
            if mf < threshold:
                ans[qi] = -1
            else:
                h = heaps[mf]
                while h and freq[h[0]] != mf:
                    heapq.heappop(h)
                ans[qi] = order[h[0]]
        return ans
