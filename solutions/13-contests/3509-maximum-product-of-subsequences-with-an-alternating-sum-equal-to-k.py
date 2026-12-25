"""
3509. Maximum Product of Subsequences With an Alternating Sum Equal to K
https://leetcode.com/problems/maximum-product-of-subsequences-with-an-alternating-sum-equal-to-k/

Pattern: DP over alternating sum, next parity, and capped products
Time: O(n * S * P)  Space: O(S * P)
Find a non-empty subsequence whose alternating sum is k and whose
product is as large as possible without exceeding limit. Return
-1 if none exists. n ≤ 150, nums[i] ≤ 12, limit ≤ 5000.

EN:
The alternating sum stays between -12n and 12n, so a k outside
that range is impossible. Keep, for each next parity and each
sum, the products seen so far. A product above limit is stored
as one overflow marker, because only a later zero can bring it
back under the limit. For each number, copy the old states, start
a new subsequence with that number, and extend every old state by
adding or subtracting the number according to the next parity.
Track the best product that reaches sum k and stays within limit.

UZ:
Navbatma-navbat yig'indi -12n va 12n orasida qoladi, shuning
uchun bu oraliqdan tashqaridagi k mumkin emas. Har bir keyingi
juftlik va har bir yig'indi uchun shu paytgacha ko'rilgan
ko'paytmalarni saqlaymiz. Limitdan katta ko'paytma bitta
overflow belgisi bilan yoziladi, chunki uni limit ostiga faqat
keyingi nol qaytara oladi. Har bir son uchun eski holatlarni
nusxalaymiz, shu son bilan yangi qismketma-ketlik boshlaymiz va
har bir eski holatni keyingi juftlikka qarab sonni qo'shib yoki
ayirib davom ettiramiz. Yig'indisi k bo'lgan va limitdan
oshmagan eng yaxshi ko'paytmani saqlaymiz.
"""


class Solution:
    def maxProduct(self, nums: list[int], k: int, limit: int) -> int:
        n = len(nums)
        bound = 12 * n
        if k < -bound or k > bound:
            return -1
        # products that already exceed limit are kept as one overflow marker:
        # they cannot become valid again unless a later 0 makes the product 0.
        overflow = limit + 1
        # dp[next parity][sum]: next parity 0 means the next chosen index is even
        dp = [{}, {}]
        best = -1

        def add(bucket, sm, prod):
            if prod > limit:
                prod = overflow
            cur = bucket.get(sm)
            if cur is None:
                bucket[sm] = {prod}
            else:
                cur.add(prod)

        for x in nums:
            ndp = [{}, {}]
            for par in range(2):
                for sm, prods in dp[par].items():
                    ndp[par].setdefault(sm, set()).update(prods)
            # start a new subsequence with x
            start_prod = x if x <= limit else overflow
            add(ndp[1], x, start_prod)
            if x == k and start_prod <= limit and start_prod > best:
                best = start_prod
            for par in range(2):
                for sm, prods in dp[par].items():
                    for prod in prods:
                        if prod == overflow:
                            np = 0 if x == 0 else overflow
                        else:
                            np = prod * x
                            if np > limit:
                                np = overflow
                        if par == 0:
                            nsm = sm + x
                            npar = 1
                        else:
                            nsm = sm - x
                            npar = 0
                        add(ndp[npar], nsm, np)
                        if nsm == k and np <= limit and np > best:
                            best = np
            dp = ndp
        return best
