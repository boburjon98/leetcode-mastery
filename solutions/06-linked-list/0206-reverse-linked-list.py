"""
206. Reverse Linked List
https://leetcode.com/problems/reverse-linked-list/

Pattern: Linked List — iterative pointer reversal.
Time: O(n)  Space: O(1)
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        return prev
