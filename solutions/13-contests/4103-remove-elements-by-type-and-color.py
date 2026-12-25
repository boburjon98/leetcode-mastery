"""
4103. Remove Elements by Type and Color
https://leetcode.com/problems/remove-elements-by-type-and-color/

Pattern: Stack runs of equal type and color, remove a full group
Time: O(n)  Space: O(n)
Remove groups of exactly groupSize[t] consecutive elements with
the same type t and the same color, until nothing remains.
n ≤ 1e5.

EN:
Scan left to right and keep a stack of runs. Each run stores the
type, the color, and how many consecutive elements it holds. A
new element with the same type and color extends the top run;
otherwise it starts a new run. Whenever the top run reaches the
required group size for its type, pop that run. The scan can
remove everything exactly when the stack is empty at the end.

UZ:
Chapdan o'ngga yuramiz va bir xil yugurishlar stekini saqlaymiz.
Har bir yugurish tur, rang va ketma-ket elementlar sonini
saqlaydi. Xuddi shu tur va rangdagi yangi element yuqoridagi
yugurishni uzaytiradi; aks holda yangi yugurish boshlanadi.
Yuqoridagi yugurish o'z turi uchun kerakli guruh hajmiga
yetganda, shu yugurishni olib tashlaymiz. Oxirida stek bo'sh
bo'lsa, hamma elementni olib tashlash mumkin.
"""


class Solution:
    def canRemoveAll(self, types: list[int], colors: list[int], groupSize: list[int]) -> bool:
        stack = []
        for t, c in zip(types, colors):
            if stack and stack[-1][0] == t and stack[-1][1] == c:
                stack[-1][2] += 1
            else:
                stack.append([t, c, 1])
            if stack[-1][2] == groupSize[t]:
                stack.pop()
        return not stack
