"""
3862. Find the Smallest Balanced Index
https://leetcode.com/problems/find-the-smallest-balanced-index/

Pattern: Prefix sum against a capped suffix product
Time: O(n)  Space: O(n)
Find the smallest index whose left sum equals the product of the
elements on its right. n ≤ 1e5 and values ≤ 1e9, so the product
must stop growing once it exceeds the total sum.

EN:
The left sum of any index is at most the total sum. Build suffix
products from the right, and once a product exceeds the total sum,
mark every earlier suffix as overflowed and stop multiplying. Then
scan from the left. The left sum starts at 0, which is the empty
prefix. An index is balanced when its suffix product did not
overflow and equals the current left sum. The first such index is
the answer. If the scan finishes, return -1.

UZ:
Har qanday indeksning chap yig'indisi umumiy yig'indidan oshmaydi.
O'ngdan suffiks ko'paytmalarini quramiz va ko'paytma umumiy
yig'indidan oshishi bilan oldingi barcha suffikslarni toshgan deb
belgilaymiz va ko'paytirishni to'xtatamiz. Keyin chapdan yuramiz.
Chap yig'indi 0 dan boshlanadi, bu bo'sh prefiks. Indeks, suffiks
ko'paytmasi toshmagan va joriy chap yig'indiga teng bo'lsa,
muvozanatli. Birinchi shunday indeks javobdir. Yurish tugasa, -1
qaytaramiz.
"""


class Solution:
    def smallestBalancedIndex(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        suffix = [1] * (n + 1)
        overflow = [False] * (n + 1)
        prod = 1
        over = False
        for i in range(n - 1, -1, -1):
            suffix[i] = prod
            overflow[i] = over
            if not over:
                prod *= nums[i]
                if prod > total:
                    over = True
                    prod = total + 1
        left = 0
        for i in range(n):
            right = suffix[i]
            if not overflow[i] and left == right:
                return i
            left += nums[i]
        return -1
