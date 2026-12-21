"""
3622. Check Divisibility by Digit Sum and Product
https://leetcode.com/problems/check-divisibility-by-digit-sum-and-product/

Pattern: Extract digits, then test divisibility by sum plus product
Time: O(log n)  Space: O(1)
n is divisible by the sum of its digit sum and digit product.
n ≤ 1e6.

EN:
Peel digits from n, adding each digit into the digit sum and
multiplying it into the digit product. The divisor is that sum plus
that product. Return true only when the divisor is nonzero and n is
divisible by it.

UZ:
n dan raqamlarni ajratib, har bir raqamni raqamlar yig'indisiga
qo'shamiz va raqamlar ko'paytmasiga ko'paytiramiz. Bo'luvchi shu
yig'indi va ko'paytmaning yig'indisidir. Bo'luvchi nolga teng
bo'lmasa va n unga bo'linsa, true qaytaramiz.
"""


class Solution:
    def checkDivisibility(self, n: int) -> bool:
        s = 0
        p = 1
        x = n
        while x:
            d = x % 10
            s += d
            p *= d
            x //= 10
        div = s + p
        return div != 0 and n % div == 0
