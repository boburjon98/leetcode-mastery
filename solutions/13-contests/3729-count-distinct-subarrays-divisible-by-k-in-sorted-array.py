"""
3729. Count Distinct Subarrays Divisible by K in Sorted Array
https://leetcode.com/problems/count-distinct-subarrays-divisible-by-k-in-sorted-array/

Pattern: Prefix remainders with constant-run deduplication
Time: O(n)  Space: O(n)
Count distinct value sequences whose subarray sum is divisible by k.
n ≤ 1e5, values and k ≤ 1e9, and nums is non-decreasing.

EN:
Prefix sums modulo k count every good subarray occurrence: a subarray
is good when its two prefix remainders match. That count treats equal
sequences at different indices as separate.

Because the array is sorted, each value occupies one contiguous run.
A sequence that uses at least two distinct values can occur only once,
since the run boundaries fix its position. The only repeated sequences
are constant ones. For a run of value v and length c, a constant
subarray of length L occurs c - L + 1 times, and it is good when
v * L is divisible by k.

Count every good occurrence, subtract every good constant occurrence,
then add back one copy of each good constant length. The result is the
number of distinct good sequences.

UZ:
k moduli bo'yicha prefiks yig'indilari har bir yaxshi qismmassiv
uchrashini sanaydi: ikki prefiks qoldig'i teng bo'lsa, qismmassiv
yaxshi. Bu sanoq turli indekslardagi bir xil ketma-ketliklarni alohida
deb oladi.

Massiv tartiblangani uchun har qiymat bitta tutash yugurishda turadi.
Kamida ikki xil qiymat ishlatgan ketma-ketlik faqat bir marta
uchraydi, chunki yugurish chegaralari uning o'rnini belgilaydi.
Takrorlanadigan ketma-ketliklar faqat doimiylari. v qiymatli va c
uzunlikdagi yugurishda L uzunlikdagi doimiy qismmassiv c - L + 1
marta uchraydi va v * L k ga bo'linsa yaxshi.

Har yaxshi uchrashni sanaymiz, har yaxshi doimiy uchrashni ayiramiz,
keyin har yaxshi doimiy uzunlikdan bitta nusxa qaytaramiz. Natija
turli yaxshi ketma-ketliklar soni.
"""

from collections import defaultdict


class Solution:
    def numGoodSubarrays(self, nums: list[int], k: int) -> int:
        n = len(nums)
        freq = defaultdict(int)
        freq[0] = 1
        pref = 0
        all_good = 0
        for x in nums:
            pref = (pref + x) % k
            all_good += freq[pref]
            freq[pref] += 1

        uni_occ = 0
        uni_dist = 0
        i = 0
        while i < n:
            j = i
            while j < n and nums[j] == nums[i]:
                j += 1
            c = j - i
            v = nums[i]
            for length in range(1, c + 1):
                if (v * length) % k == 0:
                    uni_occ += c - length + 1
                    uni_dist += 1
            i = j
        return all_good - uni_occ + uni_dist
