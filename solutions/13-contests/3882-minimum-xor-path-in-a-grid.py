"""
3882. Minimum XOR Path in a Grid
https://leetcode.com/problems/minimum-xor-path-in-a-grid/

Pattern: Reachable XOR bitsets on a right/down grid
Time: O(m * n * B)  Space: O(m * n)
A path may move only right or down. Its cost is the XOR of every
cell on the path. Cell values are at most 1023, so every path XOR
fits in 10 bits. m * n ≤ 1000.

EN:
Store at each cell a bitset of XOR values that can reach it. The
start cell contributes only its own value. Every other cell unions
the bitsets of the cell above and the cell to the left, then XORs
each reachable value with the current cell. Because the values use
at most 10 bits, that XOR only permutes bits inside 0..1023. After
the grid is filled, the lowest set bit at the bottom-right cell is
the minimum path XOR.

UZ:
Har bir katakda unga yetib boradigan XOR qiymatlari bitsetini
saqlaymiz. Boshlang'ich katak faqat o'z qiymatini beradi. Boshqa
har bir katak yuqoridagi va chapdagi katak bitsetlarini birlashtiradi,
keyin har bir yetib borilgan qiymatni joriy katak bilan XOR qiladi.
Qiymatlar ko'pi bilan 10 bit bo'lgani uchun bu XOR faqat 0..1023
ichidagi bitlarni almashtiradi. To'r to'ldirilgach, pastki o'ng
katakdagi eng past o'rnatilgan bit minimal yo'l XOR idir.
"""


class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        # reachable xor bitsets as python ints, values 0..1023
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1 << grid[0][0]
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                mask = 0
                if i:
                    mask |= dp[i - 1][j]
                if j:
                    mask |= dp[i][j - 1]
                v = grid[i][j]
                # shift bits by xor v: for each bit b set, set b^v
                out = 0
                mm = mask
                while mm:
                    b = (mm & -mm).bit_length() - 1
                    out |= 1 << (b ^ v)
                    mm ^= mm & -mm
                dp[i][j] = out
        bits = dp[m - 1][n - 1]
        return (bits & -bits).bit_length() - 1
