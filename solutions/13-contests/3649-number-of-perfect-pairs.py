"""
3649. Number of Perfect Pairs
https://leetcode.com/problems/number-of-perfect-pairs/

Pattern: Sort absolute values and scan with two pointers
Time: O(n log n)  Space: O(n)
A pair is perfect when the nearer of |a-b| and |a+b| is at
most the smaller absolute value, and the farther one is at
least the larger absolute value. n ≤ 1e5.

EN:
The signs do not change the two absolute comparisons, so each
value can be replaced by its absolute value. After sorting
those absolute values, a larger value pairs with a smaller
one exactly when the larger is at most twice the smaller.
For each left value, the right pointer walks to the last
value that still satisfies that bound, and every index in
between forms a perfect pair with the left value.

UZ:
Ishoralar ikki absolut taqqoslashni o'zgartirmaydi, shuning
uchun har bir qiymatni uning absolut qiymati bilan almashtirish
mumkin. Shu absolut qiymatlarni saralagach, kattaroq qiymat
kichikrog'i bilan aynan kattasi kichigining ikki baravaridan
oshmasa juft bo'ladi. Har bir chap qiymat uchun o'ng ko'rsatkich
shu chegarani hali qanoatlantiradigan oxirgi qiymatgacha
yuradi, va oradagi har bir indeks chap qiymat bilan mukammal
juft hosil qiladi.
"""


from typing import List


class Solution:
    def perfectPairs(self, nums: List[int]) -> int:
        vals = sorted(abs(x) for x in nums)
        n = len(vals)
        ans = 0
        right = 0
        for left in range(n):
            if right < left:
                right = left
            while right < n and vals[right] <= 2 * vals[left]:
                right += 1
            ans += right - left - 1
        return ans
