"""
155. Min Stack
https://leetcode.com/problems/min-stack/

Pattern: Stack — store (value, min_so_far) pairs.
Time: O(1) per op  Space: O(n)
"""


class MinStack:
    def __init__(self) -> None:
        self._stack: list[tuple[int, int]] = []

    def push(self, val: int) -> None:
        cur_min = val if not self._stack else min(val, self._stack[-1][1])
        self._stack.append((val, cur_min))

    def pop(self) -> None:
        self._stack.pop()

    def top(self) -> int:
        return self._stack[-1][0]

    def getMin(self) -> int:
        return self._stack[-1][1]
