"""
3715. Sum of Perfect Square Ancestors
https://leetcode.com/problems/sum-of-perfect-square-ancestors/

Pattern: Square-free kernel + tree frequency count
Time: O(n log A + A log log A)  Space: O(n + A)
Count, for every non-root node, how many ancestors multiply with it
to a perfect square, then sum those counts. n ≤ 1e5, values ≤ 1e5.

EN:
A product is a perfect square exactly when both numbers have the
same square-free kernel: the product of the primes whose exponents
are odd. Build a smallest-prime table, then replace every node value
by that kernel. Walk the tree from the root with an explicit stack.
On entering a node, the number of ancestors with the same kernel is
already stored in a counter, so add that count and then record the
node. On leaving the node, remove it so a later branch does not see
it. The root is skipped because the sum starts at node 1.

UZ:
Ko'paytma aynan ikkala sonning kvadratsiz yadrosi bir xil bo'lganda
to'liq kvadrat bo'ladi: darajasi toq bo'lgan tub sonlar ko'paytmasi.
Eng kichik tub bo'luvchi jadvalini quramiz, so'ng har tugun
qiymatini shu yadroga almashtiramiz. Daraxtni ildizdan aniq stek
bilan yuramiz. Tugunga kirganda, bir xil yadroli ajdodlar soni
hisoblagichda allaqachon turadi, shuning uchun shu sonni qo'shamiz
va tugunni yozamiz. Tugundan chiqganda uni olib tashlaymiz, keyingi
shox uni ko'rmasligi uchun. Yig'indi 1-tugundan boshlangani uchun
ildiz o'tkazib yuboriladi.
"""


class Solution:
    def sumOfAncestors(self, n: int, edges: list[list[int]], nums: list[int]) -> int:
        mx = max(nums)
        spf = list(range(mx + 1))
        r = int(mx**0.5)
        for i in range(2, r + 1):
            if spf[i] == i:
                for j in range(i * i, mx + 1, i):
                    if spf[j] == j:
                        spf[j] = i

        def kernel(x):
            res = 1
            while x > 1:
                p = spf[x]
                odd = False
                while x % p == 0:
                    x //= p
                    odd = not odd
                if odd:
                    res *= p
            return res

        ker = [kernel(x) for x in nums]
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        cnt = {}
        ans = 0
        stack = [(0, -1, 0)]
        while stack:
            u, p, state = stack.pop()
            k = ker[u]
            if state == 0:
                if u:
                    ans += cnt.get(k, 0)
                cnt[k] = cnt.get(k, 0) + 1
                stack.append((u, p, 1))
                for v in g[u]:
                    if v != p:
                        stack.append((v, u, 0))
            else:
                cnt[k] -= 1
        return ans
