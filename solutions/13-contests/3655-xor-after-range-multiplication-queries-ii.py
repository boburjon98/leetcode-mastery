"""
3655. XOR After Range Multiplication Queries II
https://leetcode.com/problems/xor-after-range-multiplication-queries-ii/

Pattern: Square-root split plus multiplicative difference on step chains
Time: O((n + q) * sqrt(n))  Space: O(n + q)
Each query multiplies nums[l], nums[l+k], ... while the index stays
≤ r, modulo 1e9+7. Return the XOR of the final array.
n, q ≤ 1e5, so applying every query directly is too slow.

EN:
A large step k touches few indices, so those queries are applied
directly onto a multiplier array. A small step is grouped by k.
For one residue class of that step, the touched indices form a
chain. Each query multiplies a prefix of the chain, which is a
range update: multiply the difference at the first touched chain
position by v, and multiply the position after the last touched
index by the modular inverse of v. A prefix product along the chain
turns the difference array into the multiplier of every index.
After every step size is processed, multiply the original values
by their multipliers and XOR the results.

UZ:
Katta qadam k kam indeksga tegadi, shuning uchun bunday so'rovlar
ko'paytuvchi massivga to'g'ridan-to'g'ri qo'llanadi. Kichik qadam
k bo'yicha guruhlanadi. Shu qadamning bitta qoldiq sinfi uchun
tegishli indekslar zanjir hosil qiladi. Har bir so'rov zanjirning
prefiksini ko'paytiradi, bu esa oraliq yangilanishi: birinchi
tegishli zanjir pozitsiyasidagi farqni v ga, oxirgi tegishli
indeksdan keyingi pozitsiyani esa v ning modul teskari soniga
ko'paytiramiz. Zanjir bo'ylab prefiks ko'paytma farq massivini
har bir indeksning ko'paytuvchisiga aylantiradi. Barcha qadam
o'lchamlari qayta ishlangach, asl qiymatlarni ko'paytuvchilariga
ko'paytirib, natijalarni XOR qilamiz.
"""


class Solution:
    def xorAfterQueries(self, nums: list[int], queries: list[list[int]]) -> int:
        bravexuneth = (nums, queries)
        MOD = 10**9 + 7
        n = len(nums)
        B = 320
        mul = [1] * n
        small = [[] for _ in range(B + 1)]
        for l, r, k, v in queries:
            if k > B:
                idx = l
                while idx <= r:
                    mul[idx] = mul[idx] * v % MOD
                    idx += k
            else:
                small[k].append((l, r, v))
        for k in range(1, B + 1):
            if not small[k]:
                continue
            # process each residue class
            for res in range(k):
                length = 0
                pos = res
                while pos < n:
                    length += 1
                    pos += k
                if length == 0:
                    continue
                diff = [1] * (length + 1)
                used = False
                for l, r, v in small[k]:
                    if l % k != res:
                        continue
                    # indices l, l+k, ... <= r
                    start = (l - res) // k
                    last = l + ((r - l) // k) * k
                    end = (last - res) // k
                    diff[start] = diff[start] * v % MOD
                    inv = pow(v, MOD - 2, MOD)
                    diff[end + 1] = diff[end + 1] * inv % MOD
                    used = True
                if not used:
                    continue
                cur = 1
                pos = res
                i = 0
                while pos < n:
                    cur = cur * diff[i] % MOD
                    mul[pos] = mul[pos] * cur % MOD
                    pos += k
                    i += 1
        ans = 0
        for i, x in enumerate(nums):
            ans ^= x * mul[i] % MOD
        return ans
