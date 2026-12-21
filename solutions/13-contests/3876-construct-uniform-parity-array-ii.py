"""
3876. Construct Uniform Parity Array II
https://leetcode.com/problems/construct-uniform-parity-array-ii/

Pattern: Keep evens, or turn every even into an odd with the smallest odd
Time: O(n)  Space: O(n)
Build nums2 with one parity. Each value is either kept or
replaced by nums1[i] - nums1[j] ≥ 1. n ≤ 1e5, nums1[i] ≤ 1e9.
All values are distinct.

EN:
If every value is already even, keep the array unchanged. If
any odd value exists, the smallest odd cannot become even,
because the only smaller values would make the difference
negative or the subtraction would need a smaller odd that does
not exist. So the target parity must be odd. An even value can
become odd exactly when it is larger than the smallest odd,
by subtracting that odd. Return whether every value is odd or
larger than the smallest odd.

UZ:
Barcha qiymatlar allaqachon juft bo'lsa, massivni o'zgarishsiz
qoldiramiz. Birorta toq qiymat bo'lsa, eng kichik toq son juft
bo'la olmaydi, chunki undan kichik qiymat ayirmasi manfiy
bo'ladi yoki ayirish uchun undan kichik toq son yo'q. Shuning
uchun maqsad juftlik toq bo'lishi kerak. Juft qiymat eng kichik
toq sondan katta bo'lgandagina, shu toqni ayirib, toq bo'la
oladi. Har bir qiymat toq yoki eng kichik toqdan katta
ekanini qaytaramiz.
"""


class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        odds = [x for x in nums1 if x % 2]
        if not odds:
            return True
        smallest_odd = min(odds)
        return all(x % 2 == 1 or x > smallest_odd for x in nums1)
