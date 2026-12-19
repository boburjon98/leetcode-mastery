"""
3681. Maximum XOR of Subsequences
https://leetcode.com/problems/maximum-xor-of-subsequences/

Pattern: Linear basis for maximum subset XOR
Time: O(n · 31)  Space: O(31)
Maximize X XOR Y where X and Y are XORs of two subsequences.
n ≤ 1e5 and nums[i] ≤ 1e9, so a 31-bit Gaussian basis is enough.

EN:
An element that sits in both subsequences cancels in X XOR Y, and an
element that sits in neither contributes nothing. So X XOR Y is the XOR
of the elements that appear in exactly one subsequence, which is any
subset XOR. Insert every number into a linear basis from the high bit
downward. Then walk the basis from the high bit and keep a basis vector
only when it raises the current answer. That answer is the maximum
subset XOR, hence the maximum X XOR Y.

UZ:
Ikkala ketma-ketlikda ham turgan element X XOR Y da bekor bo'ladi,
hech birida turmagani esa hech narsa qo'shmaydi. Shuning uchun
X XOR Y aynan bitta ketma-ketlikda uchragan elementlar xori, ya'ni
istalgan to'plam xori. Har sonni yuqori bitdan pastga chiziqli bazaga
joylaymiz. Keyin bazani yuqori bitdan yurib, faqat joriy javobni
oshiradigan vektorni saqlaymiz. Shu javob eng katta to'plam xori,
demak eng katta X XOR Y.
"""


class Solution:
    def maxXorSubsequences(self, nums: list[int]) -> int:
        basis = [0] * 31
        for x in nums:
            for b in range(30, -1, -1):
                if (x >> b) & 1:
                    if basis[b]:
                        x ^= basis[b]
                    else:
                        basis[b] = x
                        break
        ans = 0
        for b in range(30, -1, -1):
            if (ans ^ basis[b]) > ans:
                ans ^= basis[b]
        return ans
