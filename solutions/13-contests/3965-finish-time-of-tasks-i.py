"""
3965. Finish Time of Tasks I
https://leetcode.com/problems/finish-time-of-tasks-i/

Pattern: Postorder finish time from child earliest and latest
Time: O(n)  Space: O(n)
A leaf finishes at its base time. A parent waits for its latest
child, then spends the child spread plus its own base time. Return
the root finish time. n ≤ 1e5.

EN:
Build the child lists and walk the tree so every child is processed
before its parent. A leaf finish time is its base time. For any
other task, take the earliest and latest child finish times. The
task's own duration is that spread plus its base time, and its
finish time is the latest child finish time plus that duration. The
root finish time is the answer.

UZ:
Bola ro'yxatlarini quramiz va daraxtni har bir bola otasidan oldin
qayta ishlanadigan tartibda yuramiz. Bargning tugash vaqti uning
asosiy vaqtidir. Boshqa har qanday vazifa uchun bolalarning eng erta
va eng kech tugash vaqtlarini olamiz. Vazifaning o'z davomiyligi shu
farqqa asosiy vaqtni qo'shishdir, tugash vaqti esa eng kech bola
tugash vaqtiga shu davomiylikni qo'shishdir. Ildizning tugash vaqti
javobdir.
"""

from typing import List


class Solution:
    def finishTime(self, n: int, edges: List[List[int]], baseTime: List[int]) -> int:
        children = [[] for _ in range(n)]
        for u, v in edges:
            children[u].append(v)
        finish = [0] * n
        order = []
        stack = [0]
        while stack:
            u = stack.pop()
            order.append(u)
            stack.extend(children[u])
        for u in reversed(order):
            if not children[u]:
                finish[u] = baseTime[u]
                continue
            earliest = min(finish[v] for v in children[u])
            latest = max(finish[v] for v in children[u])
            finish[u] = latest + (latest - earliest) + baseTime[u]
        return finish[0]
