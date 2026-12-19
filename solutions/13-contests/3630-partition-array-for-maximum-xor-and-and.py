"""
3630. Partition Array for Maximum XOR and AND
https://leetcode.com/problems/partition-array-for-maximum-xor-and-and/

Pattern: Enumerate the AND subset, then maximize the leftover XOR split
Time: O(n * 2^n)  Space: O(2^n)
Every value belongs to exactly one of A, B, or C. The score is
XOR(A) + AND(B) + XOR(C), with an empty subsequence contributing 0.
n ≤ 19 and values are at most 1e9.

EN:
Precompute the XOR and AND of every subset. Enumerate the subset B.
The remaining values have XOR s, which must equal XOR(A) XOR XOR(C).
For any two numbers, x + y = (x XOR y) + 2 * (x AND y), so the best
split of the leftovers adds s plus twice the largest subset XOR that
uses only bits unset in s. A linear basis of the masked leftover
values yields that maximum. Track the best AND(B) plus that split
score, treating an empty B as AND 0.

UZ:
Har bir qiymat A, B yoki C dan faqat bittasiga tegishli. Ball
XOR(A) + AND(B) + XOR(C), bo'sh qism 0 hissa qo'shadi.
Har bir qism to'plamning XOR va AND qiymatini oldindan hisoblaymiz.
B qism to'plamini sanab chiqamiz. Qolgan qiymatlar XOR i s bo'lib,
u XOR(A) XOR XOR(C) ga teng. Ikkita son uchun
x + y = (x XOR y) + 2 * (x AND y), shuning uchun qolganlarni eng
yaxshi bo'lish s ni va s da o'chiq bitlardan tuzilgan eng katta
qism XOR ining ikki baravarini qo'shadi. Niqoblangan qolgan
qiymatlarning chiziqli bazasi shu maksimumni beradi. Bo'sh B uchun
AND 0 deb, AND(B) va shu bo'lish ballining eng kattasini saqlaymiz.
"""


class Solution:
    def maximizeXorAndXor(self, nums: list[int]) -> int:
        n = len(nums)
        total_xor = 0
        for x in nums:
            total_xor ^= x
        N = 1 << n
        xr = [0] * N
        ad = [0] * N
        for mask in range(1, N):
            b = mask & -mask
            i = b.bit_length() - 1
            prev = mask ^ b
            xr[mask] = xr[prev] ^ nums[i]
            ad[mask] = nums[i] if prev == 0 else (ad[prev] & nums[i])
        full = N - 1
        best = 0
        lim = (1 << 30) - 1
        for bmask in range(N):
            and_b = 0 if bmask == 0 else ad[bmask]
            s = total_xor ^ xr[bmask]
            mask = (~s) & lim
            basis = [0] * 30
            for i in range(n):
                if (bmask >> i) & 1:
                    continue
                v = nums[i] & mask
                while v:
                    hb = v.bit_length() - 1
                    if basis[hb]:
                        v ^= basis[hb]
                    else:
                        basis[hb] = v
                        break
            mx = 0
            for bit in range(29, -1, -1):
                nb = mx ^ basis[bit]
                if basis[bit] and nb > mx:
                    mx = nb
            score = and_b + s + 2 * mx
            if score > best:
                best = score
        return best
