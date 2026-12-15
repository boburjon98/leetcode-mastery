"""
141. Linked List Cycle
https://leetcode.com/problems/linked-list-cycle/

Pattern: Linked List — Floyd tortoise & hare.
Time: O(n)  Space: O(1)
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next  # type: ignore[union-attr]
            fast = fast.next.next
            if slow is fast:
                return True
        return False
