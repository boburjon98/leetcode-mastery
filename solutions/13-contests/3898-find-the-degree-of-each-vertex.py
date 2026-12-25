"""
3898. Find the Degree of Each Vertex
https://leetcode.com/problems/find-the-degree-of-each-vertex/

Pattern: Sum each adjacency-matrix row
Time: O(n^2)  Space: O(n)
matrix is the adjacency matrix of an undirected graph. Return
the degree of every vertex. n ≤ 100.

EN:
Row i lists the edges that touch vertex i. Because the graph is
undirected and has no self-loops, the degree of vertex i is the
number of 1s in that row. Sum each row and return those sums.

UZ:
i-qator i cho'qqisiga tegadigan qirralarni ko'rsatadi. Graf
yo'naltirilmagan va o'ziga qirra yo'q, shuning uchun i cho'qqi
darajasi shu qatordagi 1 lar soni. Har bir qatorni yig'ib, shu
yig'indilarni qaytaramiz.
"""


class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        return [sum(row) for row in matrix]
