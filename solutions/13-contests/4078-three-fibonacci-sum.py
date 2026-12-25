"""
4078. Three Fibonacci Sum
https://leetcode.com/problems/three-fibonacci-sum/

Pattern: Math / Fibonacci membership
Time: O(log n)  Space: O(1)
Three consecutive Fibs sum to 2·F_{i+2}; n valid ⇔ n even and n/2 is Fib.

EN:
    F_i + F_{i+1} + F_{i+2} = 2 F_{i+2}. So check n even and generate Fib
    until a > n/2; succeed iff some Fib equals n/2.

UZ:
F_i + F_{i+1} + F_{i+2} = 2 F_{i+2}. n juft va Fib ishlab chiqaramiz
a > n/2 gacha; muvaffaqiyat — ba'zi Fib = n/2.
"""


class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        if n % 2:
            return False
        t = n // 2
        a, b = 0, 1
        while a <= t:
            if a == t:
                return True
            a, b = b, a + b
        return False
