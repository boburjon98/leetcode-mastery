"""
3955. Valid Binary Strings With Cost Limit
https://leetcode.com/problems/valid-binary-strings-with-cost-limit/

Pattern: Backtracking over binary strings with no adjacent ones
Time: O(2^n)  Space: O(n)
Return every length-n binary string with no two consecutive ones
whose 0-based indices of ones sum to at most k. n ≤ 12.

EN:
Build the string from left to right. At each index, place 0 and
continue. Place 1 only when the previous character is not 1, and
add the current index to the cost. Stop a branch as soon as the
cost exceeds k. When the string reaches length n, append it to
the answer.

UZ:
Satrni chapdan o'ngga quramiz. Har bir indeksda 0 qo'yib davom
etamiz. 1 ni faqat oldingi belgi 1 bo'lmasa qo'yamiz va joriy
indeksni narxga qo'shamiz. Narx k dan oshishi bilan shoxni
to'xtatamiz. Satr n uzunlikka yetganda uni javobga qo'shamiz.
"""


class Solution:
    def generateValidStrings(self, n: int, k: int) -> list[str]:
        ans = []

        def dfs(i: int, prev1: bool, cost: int, cur: list[str]) -> None:
            if cost > k:
                return
            if i == n:
                ans.append("".join(cur))
                return
            cur.append("0")
            dfs(i + 1, False, cost, cur)
            cur.pop()
            if not prev1:
                cur.append("1")
                dfs(i + 1, True, cost + i, cur)
                cur.pop()

        dfs(0, False, 0, [])
        return ans
