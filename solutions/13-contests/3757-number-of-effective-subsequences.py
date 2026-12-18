"""
3757. Number of Effective Subsequences
https://leetcode.com/problems/number-of-effective-subsequences/

Pattern: Submask counts and inclusion-exclusion
Time: O(n + B · 2^B)  Space: O(2^B)
Count subsequences whose removal strictly lowers the array OR.
n ≤ 1e5, nums[i] ≤ 1e6, so B ≤ 20. Answer modulo 1e9+7.

EN:
Removing a subsequence is effective exactly when the remaining elements
miss at least one bit of the full OR. Count how many array values are
submasks of every mask with a subset zeta transform. For a nonempty
set S of bits from the full OR, the values that avoid every bit of S
are the submasks of the complementary mask. The other values must all
be removed, and each avoiding value may be kept or removed, which
gives 2 to the power of the avoiding count.

Those bit sets overlap, so combine them by inclusion-exclusion while
walking the nonempty submasks of the full OR. An odd number of bits
adds the count, and an even number subtracts it. The empty removal
clears no bit and is never counted.

UZ:
Qismketma-ketlikni olib tashlash faqat qolgan elementlar to'liq OR
ning kamida bitta bitini yo'qotganda samarali. Har maskaning
submaskasi bo'lgan qiymatlar sonini subset zeta o'zgartirish bilan
sanaymiz. To'liq OR dan bo'sh bo'lmagan S bitlar to'plami uchun S
ning har bitidan qochadigan qiymatlar to'ldiruvchi maskaning
submaskalari. Qolgan qiymatlarning hammasi olib tashlanishi shart,
qochadigan har qiymat esa qolishi yoki olib tashlanishi mumkin, bu
qochadiganlar sonining darajasidagi 2 ni beradi.

Bu bit to'plamlari ustma-ust tushadi, shuning uchun to'liq OR ning
bo'sh bo'lmagan submaskalarini yurib, ularni inclusion-exclusion
bilan birlashtiramiz. Bitlar soni toq bo'lsa sanoq qo'shiladi, juft
bo'lsa ayiriladi. Bo'sh olib tashlash hech bitni tozalamaydi va
hech qachon sanalmaydi.
"""


class Solution:
    def countEffective(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        bits = max(nums).bit_length()
        size = 1 << bits
        freq = [0] * size
        total = 0
        for x in nums:
            freq[x] += 1
            total |= x
        sub = freq[:]
        for i in range(bits):
            bit = 1 << i
            for mask in range(size):
                if mask & bit:
                    sub[mask] += sub[mask ^ bit]
        n = len(nums)
        full = size - 1
        ans = 0
        subset = total
        while subset:
            union = n - sub[full ^ subset]
            ways = pow(2, n - union, mod)
            if subset.bit_count() % 2:
                ans = (ans + ways) % mod
            else:
                ans = (ans - ways) % mod
            subset = (subset - 1) & total
        return ans
