"""
3896. Minimum Operations to Transform Array into Alternating Prime
https://leetcode.com/problems/minimum-operations-to-transform-array-into-alternating-prime/

Pattern: Sieve and nearest valid value
Time: O(M log log M + n)  Space: O(M)
Increment values until even indices are prime and odd indices are not.
n, nums[i] ≤ 1e5. M is a little above the largest value.

EN:
Each index is independent, because an operation changes only one
element. Build a prime table up to max(nums) + 150. The largest prime
gap below 1e5 is smaller than 150, so every even index can walk upward
to the next prime without leaving the table.

On an even index, add the distance to that next prime, or zero when
the value is already prime. On an odd index, the value must become
non-prime. The value 2 is the only even prime, and one increment
lands on 3, which is still prime, so 2 needs two increments to reach
4. Any other prime needs one increment, because the next integer is
even and greater than 2. A value that is already non-prime needs
nothing.

UZ:
Har indeks mustaqil, chunki bitta amal faqat bitta elementni
o'zgartiradi. max(nums) + 150 gacha tub sonlar jadvalini quramiz.
1e5 dan past eng katta tub oralig'i 150 dan kichik, shuning uchun
har juft indeks jadvaldan chiqmasdan keyingi tub songa ko'tarila
oladi.

Juft indeksda shu keyingi tub songacha masofani qo'shamiz, qiymat
allaqachon tub bo'lsa nol. Toq indeksda qiymat tub bo'lmasligi
kerak. 2 yagona juft tub son, bitta oshirish 3 ga olib keladi va u
hali tub, shuning uchun 2 ga 4 ga yetish uchun ikki oshirish kerak.
Boshqa tub songa bitta oshirish yetadi, chunki keyingi butun son
juft va 2 dan katta. Allaqachon tub bo'lmagan qiymat hech narsa
talab qilmaydi.
"""


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        limit = max(nums) + 150
        is_prime = [True] * (limit + 1)
        is_prime[0] = is_prime[1] = False
        for p in range(2, int(limit**0.5) + 1):
            if is_prime[p]:
                step = p
                start = p * p
                is_prime[start : limit + 1 : step] = [False] * (((limit - start) // step) + 1)

        def next_prime(x: int) -> int:
            while not is_prime[x]:
                x += 1
            return x

        ans = 0
        for i, x in enumerate(nums):
            if i % 2 == 0:
                ans += next_prime(x) - x
            elif x == 2:
                ans += 2
            elif is_prime[x]:
                ans += 1
        return ans
