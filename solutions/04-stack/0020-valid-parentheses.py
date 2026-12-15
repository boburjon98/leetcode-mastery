"""
20. Valid Parentheses
https://leetcode.com/problems/valid-parentheses/

Pattern: Stack — matching pairs.
Time: O(n)  Space: O(n)
"""


class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack: list[str] = []
        for ch in s:
            if ch in "([{":
                stack.append(ch)
            else:
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
        return not stack
