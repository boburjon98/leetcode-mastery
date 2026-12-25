"""
4126. Count Valid K-Distance Strings
https://leetcode.com/problems/count-valid-k-distance-strings/

Pattern: Combinatorics + modular exponentiation
Time: O(log n)  Space: O(1)

EN:
Constraint s[i] != s[i+k] only links indices that share a residue mod k, so
the string splits into k independent chains. A chain of length L has
26 * 25^(L-1) fillings. With n = q*k + r we get r chains of length q+1 and
(k-r) of length q. Multiply under mod 1e9+7.

UZ:
s[i] != s[i+k] faqat mod k bo'yicha bir xil qoldiqdagi indekslarni bog'laydi —
satr k ta mustaqil zanjirga bo'linadi. Uzunligi L bo'lgan zanjir:
26 * 25^(L-1). n = q*k + r bo'lsa: r ta (q+1) va (k-r) ta q uzunlikdagi
zanjir. 1e9+7 moduli ostida ko'paytiramiz.
"""


class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        q, r = divmod(n, k)

        def chain(length: int) -> int:
            return 26 * pow(25, length - 1, MOD) % MOD

        return pow(chain(q + 1), r, MOD) * pow(chain(q), k - r, MOD) % MOD
