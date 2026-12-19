"""
3859. Count Subarrays With K Distinct Integers
https://leetcode.com/problems/count-subarrays-with-k-distinct-integers/

Pattern: Two sliding windows with frequency-good counts
Time: O(n)  Space: O(n)
Count subarrays with exactly k distinct values, each appearing at least
m times. n ≤ 1e5, so every window move must be O(1) amortized.

EN:
For a fixed right end r, the starts that still keep at most k distinct
values form a suffix [left, r]. Among those starts, a subarray is valid
only when it has exactly k distinct values and every one of them occurs
at least m times. Shrinking the window from the left can only drop a
frequency, so once a start fails that test, every later start fails too.
The valid starts are therefore a prefix of [left, r].

Maintain two windows that both end at r. The left window tracks the
shortest start `left` whose distinct count is at most k. The cut window
starts at the same place and then advances while the current subarray
is still fully good: exactly k distinct values and `good == k` values
already at frequency m or more. After that advance, `cut - left` is the
number of valid starts for this r. On the next right end, frequencies
can only rise, so the first failing start can only move farther right;
the cut pointer never needs to move backward. Each index enters and
leaves each window once, which keeps the scan linear.

UZ:
Har bir o'ng chegara r uchun ko'pi bilan k xil qiymat qoldiradigan
boshlanishlar [left, r] suffiksini tashkil qiladi. Shu boshlanishlar
orasida qismmassiv faqat aniq k xil qiymatga ega bo'lib, har biri
kamida m marta uchraganda yaroqli. Oynani chapdan qisqartirish
chastotani faqat tushiradi, shuning uchun bir boshlanish yiqilsa,
keyingilari ham yiqiladi. Yaroqli boshlanishlar [left, r] ning
prefiksi bo'ladi.

Ikkala oyna ham r da tugaydi. Chap oyna distinct soni ko'pi bilan k
bo'lgan eng qisqa `left` ni saqlaydi. Cut oynasi shu joydan boshlanib,
qismmassiv hali to'liq yaroqli bo'lguncha oldinga siljiydi: aniq k
xil qiymat va `good == k`, ya'ni har biri chastotasi m yoki undan
katta. Siljishdan keyin `cut - left` shu r uchun yaroqli
boshlanishlar soni. Keyingi o'ng chegarada chastotalar faqat oshishi
mumkin, shuning uchun birinchi yaroqsiz start faqat o'ngga siljiydi
va cut orqaga qaytmaydi. Har indeks har oynaga bir marta kirib
chiqadi, skan chiziqli.
"""


class Solution:
    def countSubarrays(self, nums: list[int], k: int, m: int) -> int:
        n = len(nums)

        def add(freq, x, dist, good):
            c = freq.get(x, 0)
            if c == 0:
                dist += 1
            if c + 1 == m:
                good += 1
            freq[x] = c + 1
            return dist, good

        def rem(freq, x, dist, good):
            c = freq[x]
            if c == m:
                good -= 1
            if c == 1:
                del freq[x]
                dist -= 1
            else:
                freq[x] = c - 1
            return dist, good

        freq_l = {}
        dist_l = good_l = 0
        freq_c = {}
        dist_c = good_c = 0
        left = 0
        cut = 0
        ans = 0
        for r, x in enumerate(nums):
            dist_l, good_l = add(freq_l, x, dist_l, good_l)
            dist_c, good_c = add(freq_c, x, dist_c, good_c)
            while dist_l > k:
                dist_l, good_l = rem(freq_l, nums[left], dist_l, good_l)
                left += 1
            while cut < left:
                dist_c, good_c = rem(freq_c, nums[cut], dist_c, good_c)
                cut += 1
            while cut <= r and dist_c == k and good_c == k:
                dist_c, good_c = rem(freq_c, nums[cut], dist_c, good_c)
                cut += 1
            ans += cut - left
        return ans
