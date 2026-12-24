"""
3676. Count Bowl Subarrays
https://leetcode.com/problems/count-bowl-subarrays/

Pattern: Pair each value with its nearest greater neighbor
Time: O(n)  Space: O(n)
Count subarrays of length at least 3 whose two ends are both
strictly greater than every element between them. n ≤ 1e5.
Values are distinct.

EN:
In a bowl, one end is smaller than the other. That smaller end
must see the larger end as its nearest greater value on the
other side. If any closer value were greater, that closer value
would sit inside the subarray and would not be smaller than the
smaller end. The nearest greater value also guarantees that
every element between the two ends is smaller than the smaller
end, and the larger end is larger still. So count, for each
index, a previous greater index at least two steps away and a
next greater index at least two steps away. Each such pair is
one bowl.

UZ:
Kosada bir uch ikkinchisidan kichik. Shu kichik uch katta
uchni narigi tomondagi eng yaqin kattaroq qiymat sifatida
ko'rishi kerak. Yaqinroq biror qiymat kattaroq bo'lsa, u
qismmassiv ichida qoladi va kichik uchdan kichik bo'lmaydi.
Eng yaqin kattaroq qiymat ikki uch orasidagi har bir element
kichik uchdan kichik ekanini ham kafolatlaydi, katta uch esa
undan ham katta. Shuning uchun har bir indeks uchun kamida
ikki qadam naridagi oldingi kattaroq indeksni va keyingi
kattaroq indeksni sanaymiz. Har bir shunday juftlik bitta kosa.
"""

from typing import List


class Solution:
    def bowlSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        left = [-1] * n
        st = []
        for i, v in enumerate(nums):
            while st and nums[st[-1]] < v:
                st.pop()
            if st:
                left[i] = st[-1]
            st.append(i)

        right = [n] * n
        st = []
        for i in range(n - 1, -1, -1):
            while st and nums[st[-1]] < nums[i]:
                st.pop()
            if st:
                right[i] = st[-1]
            st.append(i)

        ans = 0
        for i in range(n):
            if left[i] != -1 and i - left[i] >= 2:
                ans += 1
            if right[i] != n and right[i] - i >= 2:
                ans += 1
        return ans
