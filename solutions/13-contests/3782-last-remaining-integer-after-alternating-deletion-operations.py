"""
3782. Last Remaining Integer After Alternating Deletion Operations
https://leetcode.com/problems/last-remaining-integer-after-alternating-deletion-operations/

Pattern: Arithmetic progression of survivors
Time: O(log n)  Space: O(1)
Alternate left and right deletions of every second value until one
integer from 1..n remains. n ≤ 1e15, so the list is never built.

EN:
Survivors always form an arithmetic progression: head, common difference
step, and remaining length. Start with head = 1, step = 1, length = n.
A left pass keeps even offsets, so the head stays and the length becomes
ceil(length / 2). A right pass keeps the rightmost value; when the
current length is even the leftmost survivor moves forward by one step,
and when it is odd the head stays. After every pass the step doubles and
the direction flips. Stop when one value remains and return the head.

UZ:
Tirik qolganlar doim arifmetik progressiya: bosh, qadam va uzunlik.
Boshida head = 1, step = 1, length = n. Chap o'tish juft ofsetlarni
qoldiradi, shuning uchun bosh o'zgarmaydi va uzunlik ceil(length / 2)
bo'ladi. O'ng o'tish eng o'ng qiymatni saqlaydi; uzunlik juft bo'lsa
chapdagi tirik qiymat bir qadam oldinga siljiydi, toq bo'lsa bosh
qoladi. Har o'tishdan keyin qadam ikkilanadi va yo'nalish almashadi.
Bitta qiymat qolganda boshni qaytaramiz.
"""


class Solution:
    def lastInteger(self, n: int) -> int:
        head, step, length = 1, 1, n
        left = True
        while length > 1:
            if left:
                # delete every second from the left; keep even offsets
                length = (length + 1) // 2
            else:
                # delete every second from the right; keep the right end
                if length % 2 == 0:
                    head += step
                length = (length + 1) // 2
            step *= 2
            left = not left
        return head
