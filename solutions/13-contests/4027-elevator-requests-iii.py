"""
4027. Elevator Requests III
https://leetcode.com/problems/elevator-requests-iii/

Pattern: Bitmask DP over request order
Time: O(2^m · m²)  Space: O(2^m · m)
Fulfill every elevator request at the earliest time. There are at most
16 requests, so the visit order can be searched by mask. Floors may be
up to 1e9, but only request floors matter.

EN:
The state is the set of requests already fulfilled and the request
whose floor the elevator last settled on. Moving between two floors
can fulfill a request whose floor lies strictly between them, as soon
as that request has arrived by the passing time. On arrival, wait if
the target request has not arrived yet, then fulfill every request on
that floor whose arrival time has come. Start from time 0 and the
requests already fulfillable on the start floor, then extend the mask
by visiting each unfinished request. The answer is the minimum time
among states that have fulfilled every request.

UZ:
Holat allaqachon bajarilgan so'rovlar to'plami va lift oxirgi marta
to'xtagan so'rov qavatidir. Ikki qavat orasida yurish, o'tish vaqtida
so'rov kelgan bo'lsa, qavati qat'iy orada bo'lgan so'rovni bajarishi
mumkin. Yetib kelganda, maqsad so'rov hali kelmagan bo'lsa kutamiz,
so'ng shu qavatdagi kelish vaqti yetgan har so'rovni bajaramiz.
0-vaqtdan va boshlang'ich qavatda allaqachon bajariladigan
so'rovlardan boshlaymiz, so'ng har bajarilmagan so'rovga borib
niqobni kengaytiramiz. Javob barcha so'rovlar bajarilgan holatlar
orasidagi eng kichik vaqt.
"""


class Solution:
    def elevatorRequests(self, n: int, start: int, requests: list[list[int]]) -> int:
        m = len(requests)
        arr = [a for a, _ in requests]
        fl = [f for _, f in requests]
        INF = 10**30
        dp = [[INF] * m for _ in range(1 << m)]

        def between(x, a, b):
            lo, hi = (a, b) if a <= b else (b, a)
            return lo < x < hi

        def apply_move(t, src, dst, mask):
            for i in range(m):
                if (mask >> i) & 1:
                    continue
                if between(fl[i], src, dst):
                    pass_t = t + abs(src - fl[i])
                    if arr[i] <= pass_t:
                        mask |= 1 << i
            nt = t + abs(src - dst)
            return nt, mask

        def settle(nt, floor, mask, target):
            if arr[target] > nt:
                nt = arr[target]
            for k in range(m):
                if fl[k] == floor and arr[k] <= nt:
                    mask |= 1 << k
            return nt, mask

        # requests already fulfillable at the start floor
        start_mask = 0
        for k in range(m):
            if fl[k] == start and arr[k] <= 0:
                start_mask |= 1 << k

        for i in range(m):
            nt, mask = apply_move(0, start, fl[i], start_mask)
            nt, mask = settle(nt, fl[i], mask, i)
            if nt < dp[mask][i]:
                dp[mask][i] = nt

        full = (1 << m) - 1
        for mask in range(1 << m):
            for i in range(m):
                if dp[mask][i] == INF:
                    continue
                for j in range(m):
                    if (mask >> j) & 1:
                        continue
                    nt, nmask = apply_move(dp[mask][i], fl[i], fl[j], mask)
                    nt, nmask = settle(nt, fl[j], nmask, j)
                    if nt < dp[nmask][j]:
                        dp[nmask][j] = nt
        return min(dp[full])
