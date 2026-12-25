"""
3594. Minimum Time to Transport All Individuals
https://leetcode.com/problems/minimum-time-to-transport-all-individuals/

Pattern: Dijkstra over masks, boat side, and cyclic stage
Time: O(3^n * k * m log(states))  Space: O(2^n * m)
The boat carries at most k people. Crossing time is the slowest
person times the current stage multiplier, then the stage advances
by the floored duration. Someone must bring the boat back while
people remain. Return the minimum time, or -1 if transport is
impossible. n ≤ 12.

EN:
A state records who is still at the base, which side the boat is
on, and the current stage. From the base, every nonempty group of
at most k waiting people may cross; the group time is the maximum
base time times the stage multiplier. If anyone remains, the boat
is then at the destination. From the destination, one person who
has already crossed returns alone. Each trip advances the stage by
the floored trip time modulo m. Dijkstra keeps the cheapest time
for every state and stops when nobody remains at the base. If that
state is never reached, the answer is -1.

UZ:
Holat bazada hali kim qolganini, qayiq qaysi tomonda ekanini va
joriy bosqichni saqlaydi. Bazadan ko'pi bilan k kishi bo'lgan har
bir bo'sh bo'lmagan guruh o'tishi mumkin; guruh vaqti eng katta
asosiy vaqtni bosqich ko'paytuvchisiga ko'paytirishdir. Kimdir
qolsa, qayiq keyin manzilda bo'ladi. Manzildan allaqachon o'tgan
bir kishi yolg'iz qaytadi. Har bir safar bosqichni butun safar
vaqtining m ga bo'linmasiga siljitadi. Dijkstra har bir holat
uchun eng arzon vaqtni saqlaydi va bazada hech kim qolmaganda
to'xtaydi. Bu holat hech qachon yetilmasa, javob -1.
"""


class Solution:
    def minTime(
        self, n: int, k: int, m: int, time: list[int], mul: list[float]
    ) -> float:
        import heapq
        import math

        full = (1 << n) - 1
        max_t = [0] * (1 << n)
        for mask in range(1, 1 << n):
            lsb = mask & -mask
            i = lsb.bit_length() - 1
            prev = max_t[mask ^ lsb]
            max_t[mask] = time[i] if time[i] > prev else prev

        # dist[mask][boat][stage], boat 0 = base, 1 = destination
        inf = float("inf")
        dist = [[[inf] * m for _ in range(2)] for _ in range(1 << n)]
        dist[full][0][0] = 0.0
        pq = [(0.0, full, 0, 0)]
        while pq:
            t, mask, boat, stage = heapq.heappop(pq)
            if t > dist[mask][boat][stage]:
                continue
            if mask == 0:
                return t
            if boat == 0:
                sub = mask
                while sub:
                    if sub.bit_count() <= k:
                        cross = max_t[sub] * mul[stage]
                        nstage = (stage + math.floor(cross) % m) % m
                        nmask = mask ^ sub
                        nt = t + cross
                        if nmask == 0:
                            if nt < dist[0][1][nstage]:
                                dist[0][1][nstage] = nt
                                heapq.heappush(pq, (nt, 0, 1, nstage))
                        elif nt < dist[nmask][1][nstage]:
                            dist[nmask][1][nstage] = nt
                            heapq.heappush(pq, (nt, nmask, 1, nstage))
                    sub = (sub - 1) & mask
            else:
                dest = full ^ mask
                bit = dest
                while bit:
                    lsb = bit & -bit
                    i = lsb.bit_length() - 1
                    ret = time[i] * mul[stage]
                    nstage = (stage + math.floor(ret) % m) % m
                    nmask = mask | lsb
                    nt = t + ret
                    if nt < dist[nmask][0][nstage]:
                        dist[nmask][0][nstage] = nt
                        heapq.heappush(pq, (nt, nmask, 0, nstage))
                    bit ^= lsb
        return -1.0
