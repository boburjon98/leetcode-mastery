"""
3877. Minimum Removals to Achieve Target XOR
https://leetcode.com/problems/minimum-removals-to-achieve-target-xor/

Pattern: Meet in the middle on subset XOR
Time: O(2^{n/2} · n)  Space: O(2^{n/2})
Remove the fewest elements so the XOR of the rest equals target.
n ≤ 40, so a full subset scan is too large, but each half is small.

EN:
The XOR of the kept elements equals target exactly when the XOR of the
removed elements equals the total XOR xor target. Split the array in
half and enumerate every subset of each half, recording the smallest
subset size that produces each XOR. For every XOR found on the left,
look up the complementary XOR on the right and keep the smallest total
size. That size is the minimum number of removals. If no pair matches,
the target is impossible.

UZ:
Qolgan elementlar xori target ga teng bo'lishi olib tashlangan
elementlar xori umumiy xor xor target ga teng bo'lganda mumkin.
Massivni ikkiga bo'lib, har yarmning har to'plamini sanaymiz va har
xor ni beradigan eng kichik to'plam hajmini yozamiz. Chapda topilgan
har xor uchun o'ngda to'ldiruvchi xorni qidiramiz va eng kichik jami
hajmni saqlaymiz. Shu hajm eng kam olib tashlashlar soni. Hech juftlik
mos kelmasa, target mumkin emas.
"""


class Solution:
    def minRemovals(self, nums: list[int], target: int) -> int:
        n = len(nums)
        total = 0
        for x in nums:
            total ^= x
        need = total ^ target

        def enum(arr):
            best = {}
            m = len(arr)
            for mask in range(1 << m):
                xr = 0
                bits = 0
                for i in range(m):
                    if (mask >> i) & 1:
                        xr ^= arr[i]
                        bits += 1
                prev = best.get(xr)
                if prev is None or bits < prev:
                    best[xr] = bits
            return best

        left = enum(nums[: n // 2])
        right = enum(nums[n // 2 :])
        ans = None
        for xr, c in left.items():
            other = need ^ xr
            if other in right:
                cand = c + right[other]
                if ans is None or cand < ans:
                    ans = cand
        return -1 if ans is None else ans
