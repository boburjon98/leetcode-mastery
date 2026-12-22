"""
3739. Count Subarrays With Majority Element II
https://leetcode.com/problems/count-subarrays-with-majority-element-ii/

Pattern: Prefix balance plus Fenwick counts
Time: O(n log n)  Space: O(n)
Count subarrays in which target appears strictly more than
half the time. n ≤ 1e5.

EN:
Replace target with +1 and every other value with -1. A
subarray has target as a strict majority exactly when its
balance is positive. With prefix balances, that means the
prefix at the right end is strictly greater than the prefix
just before the left end. Scan left to right, and for each
new prefix count how many earlier prefixes are strictly
smaller, using a Fenwick tree over the shifted prefix
values.

UZ:
Targetni +1 va boshqa har bir qiymatni -1 bilan
almashtiramiz. Qism massivda target qat'iy ko'pchilik
bo'lishi uning balansi musbat bo'lishi bilan bir xil.
Prefiks balanslarida bu o'ng uchdagi prefiks chap uchdan
oldingi prefiksdan qat'iy katta ekanini bildiradi. Chapdan
o'ngga yuramiz va har bir yangi prefiks uchun undan oldingi
qat'iy kichik prefikslar sonini siljitilgan prefiks
qiymatlari ustidagi Fenwick daraxti bilan sanaymiz.
"""

from typing import List


class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        # prefix sums of +1/-1 are in [-n, n]; shift by n+1
        size = 2 * n + 3
        bit = [0] * (size + 1)

        def add(i):
            i += 1
            while i <= size:
                bit[i] += 1
                i += i & -i

        def query(i):
            # count of inserted values with index <= i
            i += 1
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        pref = 0
        add(pref + n + 1)
        ans = 0
        for x in nums:
            pref += 1 if x == target else -1
            idx = pref + n + 1
            # previous prefixes strictly less than pref
            ans += query(idx - 1)
            add(idx)
        return ans
