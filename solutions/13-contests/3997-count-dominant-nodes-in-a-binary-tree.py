"""
3997. Count Dominant Nodes in a Binary Tree
https://leetcode.com/problems/count-dominant-nodes-in-a-binary-tree/

Pattern: Postorder subtree maximum
Time: O(n)  Space: O(n)
A node is dominant when its value equals the maximum value
in its subtree. Count those nodes. n ≤ 1e5, so recursion
depth can be large; the walk is iterative.

EN:
Process the tree in postorder. After both children have
been visited, the subtree maximum of a node is the maximum
of its own value and the subtree maxima of its children.
The node is dominant exactly when its value equals that
subtree maximum. Leaves are always dominant.

UZ:
Daraxtni postorder tartibda ko'rib chiqamiz. Ikkala bola
ko'rilgach, tugunning qism daraxt maksimumi o'z qiymati va
bolalarining qism daraxt maksimumlari orasidagi eng kattasi.
Tugun aynan o'z qiymati shu qism daraxt maksimumiga teng
bo'lganda dominant. Barglar doim dominant.
"""

from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countDominantNodes(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        ans = 0
        stack = [(root, False)]
        submax = {}
        while stack:
            node, seen = stack.pop()
            if not seen:
                stack.append((node, True))
                if node.right:
                    stack.append((node.right, False))
                if node.left:
                    stack.append((node.left, False))
            else:
                mx = node.val
                if node.left:
                    mx = max(mx, submax[node.left])
                if node.right:
                    mx = max(mx, submax[node.right])
                submax[node] = mx
                if node.val == mx:
                    ans += 1
        return ans
