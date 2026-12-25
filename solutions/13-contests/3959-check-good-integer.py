"""
3959. Check Good Integer
https://leetcode.com/problems/check-good-integer/

Pattern: Compare squared-digit sum with the digit sum
Time: O(log n)  Space: O(1)
n is good when the sum of squared digits minus the digit sum is
at least 50. 1 ≤ n ≤ 1e9.

EN:
Peel digits from the right. Add each digit to the digit sum and
add its square to the square sum. After every digit is used,
return whether the square sum minus the digit sum is at least 50.

UZ:
Raqamlarni o'ngdan ajratamiz. Har bir raqamni raqamlar
yig'indisiga, uning kvadratini esa kvadratlar yig'indisiga
qo'shamiz. Barcha raqamlar ishlatilgach, kvadratlar yig'indisidan
raqamlar yig'indisini ayirganda kamida 50 chiqishini qaytaramiz.
"""


class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        digit_sum = 0
        square_sum = 0
        while n:
            d = n % 10
            digit_sum += d
            square_sum += d * d
            n //= 10
        return square_sum - digit_sum >= 50
