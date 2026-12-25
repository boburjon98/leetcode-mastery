"""
3875. Construct Uniform Parity Array I
https://leetcode.com/problems/construct-uniform-parity-array-i/

Pattern: Mixed parity can always become all odd
Time: O(1)  Space: O(1)
Build nums2 with one parity. Each value is kept or replaced by
nums1[i] - nums1[j]. n ≤ 100. Values are distinct.

EN:
If every value already has the same parity, keep the array.
That covers a single element and an all-even or all-odd array.
Otherwise the array has both parities. Keep every odd value.
Replace every even value by that value minus an odd value,
which is odd. The result is all odd, so a uniform array always
exists.

UZ:
Har bir qiymat allaqachon bir xil juftlikda bo'lsa, massivni
qoldiramiz. Bu bitta elementni va hammasi juft yoki hammasi
toq massivni qamrab oladi. Aks holda massivda ikkala juftlik
ham bor. Har bir toq qiymatni qoldiramiz. Har bir juft
qiymatni shu qiymatdan toq qiymatni ayirib almashtiramiz, bu
toq bo'ladi. Natija hammasi toq, shuning uchun bir xil
juftlikdagi massiv doim mavjud.
"""


class Solution:
    def uniformArray(self, nums1: list[int]) -> bool:
        return True
