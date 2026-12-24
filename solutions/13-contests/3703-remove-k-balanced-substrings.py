"""
3703. Remove K-Balanced Substrings
https://leetcode.com/problems/remove-k-balanced-substrings/

Pattern: Run-length stack that cancels k opens with k closes
Time: O(n)  Space: O(n)
A k-balanced block is k copies of '(' followed by k copies of
')'. Repeatedly delete such blocks and join the rest. n ≤ 1e5.

EN:
Compress the string into runs of the same parenthesis. Scan from
the left and append each character to the current run. Whenever
the top run is ')' of length at least k and the run below it is
'(' of length at least k, those two runs contain a k-balanced
block at their boundary. Remove k characters from each run and
drop a run that becomes empty. If the new top matches the run
under it, merge them. After the scan, expand the remaining runs
back into a string.

UZ:
Satrni bir xil qavslar qatorlariga siqamiz. Chapdan yurib har
bir belgini joriy qatorga qo'shamiz. Yuqoridagi qator uzunligi
kamida k bo'lgan ')' va ostidagi qator uzunligi kamida k bo'lgan
'(' bo'lsa, bu ikki qator chegarasida k-muvozanatli blok bor.
Har bir qatordan k ta belgi olib tashlaymiz va bo'shab qolgan
qatorni tashlaymiz. Yangi yuqori qator ostidagisi bilan bir xil
bo'lsa, ularni birlashtiramiz. Yurish tugagach, qolgan qatorlarni
yana satrga yoyamiz.
"""


class Solution:
    def removeSubstring(self, s: str, k: int) -> str:
        stack = []
        for ch in s:
            if stack and stack[-1][0] == ch:
                stack[-1][1] += 1
            else:
                stack.append([ch, 1])
            while (
                len(stack) >= 2
                and stack[-1][0] == ")"
                and stack[-2][0] == "("
                and stack[-1][1] >= k
                and stack[-2][1] >= k
            ):
                stack[-1][1] -= k
                stack[-2][1] -= k
                if stack[-1][1] == 0:
                    stack.pop()
                if stack and stack[-1][1] == 0:
                    stack.pop()
                if len(stack) >= 2 and stack[-1][0] == stack[-2][0]:
                    stack[-2][1] += stack[-1][1]
                    stack.pop()
        return "".join(ch * cnt for ch, cnt in stack)
