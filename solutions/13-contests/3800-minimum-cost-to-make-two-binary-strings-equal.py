"""
3800. Minimum Cost to Make Two Binary Strings Equal
https://leetcode.com/problems/minimum-cost-to-make-two-binary-strings-equal/

Pattern: Count mismatch types, then compare flip, pair, and cross costs
Time: O(n)  Space: O(1)
Make binary strings s and t equal by flips, swaps inside one
string, and swaps of the same index across the two strings.
n ≤ 1e5.

EN:
Count positions where s has 0 and t has 1, and positions where s
has 1 and t has 0. Call the larger count a and the smaller count
b. One mismatch can always be fixed by a flip. Two mismatches of
the same kind can be fixed by a swap inside one string, or by two
flips, so the cheaper of those is the pair cost. Fixing every
mismatch by flips is one candidate. Pairing the b smaller
mismatches and flipping the remaining difference is another.
A cross swap turns two opposite mismatches into two mismatches of
the same kind. Using as many such crosses as possible, then
flipping the leftover opposite mismatch and pairing the rest, is
the third candidate. Return the cheapest of the three.

UZ:
s da 0 va t da 1 bo'lgan pozitsiyalarni, hamda s da 1 va t da 0
bo'lgan pozitsiyalarni sanaymiz. Kattaroq sonni a, kichikrog'ini
b deymiz. Bitta nomuvofiqlikni har doim flip bilan tuzatish
mumkin. Bir xil turdagi ikkita nomuvofiqlikni bitta satr ichidagi
swap yoki ikkita flip bilan tuzatish mumkin, shuning uchun
ularning arzonrog'i juftlik narxi. Har bir nomuvofiqlikni flip
bilan tuzatish bitta nomzod. Kichikroq b ta nomuvofiqlikni
juftlab, qolgan farqni flip qilish boshqa nomzod. Cross swap
ikkita qarama-qarshi nomuvofiqlikni bir xil turdagi ikkita
nomuvofiqlikka aylantiradi. Shunday cross larni imkon qadar
ishlatib, qolgan bitta qarama-qarshi nomuvofiqlikni flip qilish
va qolganini juftlash uchinchi nomzod. Uchalasining eng arzonini
qaytaramiz.
"""


class Solution:
    def minimumCost(self, s: str, t: str, flipCost: int, swapCost: int, crossCost: int) -> int:
        a = b = 0
        for x, y in zip(s, t):
            if x == y:
                continue
            if x == "0":
                a += 1
            else:
                b += 1
        if a < b:
            a, b = b, a
        diff = a - b
        pair = swapCost if swapCost < 2 * flipCost else 2 * flipCost
        ans = (a + b) * flipCost
        ans = min(ans, diff * flipCost + b * pair)
        crosses = diff // 2
        ans = min(ans, crosses * crossCost + (diff % 2) * flipCost + (b + crosses) * pair)
        return ans
