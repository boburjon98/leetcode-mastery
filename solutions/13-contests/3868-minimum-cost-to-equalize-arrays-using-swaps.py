"""
3868. Minimum Cost to Equalize Arrays Using Swaps
https://leetcode.com/problems/minimum-cost-to-equalize-arrays-using-swaps/

Pattern: Frequency balance with free internal swaps
Time: O(n)  Space: O(n)
Make two arrays identical. Swaps inside one array are free; a swap
across the arrays costs 1. n ≤ 8e4.

EN:
Order inside each array does not matter, because rearranging one array
is free. The two arrays can become identical only when every value
appears an even number of times across both arrays; otherwise return
-1. Each array must then hold exactly half of every value. If nums1
holds more than half of a value, each extra copy has to cross to
nums2, and each crossing costs 1. The total cost is the sum of those
extras.

UZ:
Har massiv ichidagi tartib muhim emas, chunki bitta massivni qayta
joylash bepul. Ikki massiv faqat har qiymat ikkala massivda juft marta
uchraganda bir xil bo'la oladi; aks holda -1 qaytaramiz. Keyin har
massiv har qiymatning aynan yarmini ushlashi kerak. nums1 biror
qiymatning yarmidan ko'pini ushlasa, har ortiqcha nusxa nums2 ga
o'tishi kerak va har o'tish 1 turadi. Jami narx shu ortiqchalarning
yig'indisi.
"""


class Solution:
    def minCost(self, nums1: list[int], nums2: list[int]) -> int:
        from collections import Counter

        total = Counter(nums1)
        total.update(nums2)
        if any(v % 2 for v in total.values()):
            return -1
        c1 = Counter(nums1)
        return sum(max(0, c1[v] - total[v] // 2) for v in total)
