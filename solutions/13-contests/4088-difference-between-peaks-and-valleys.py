"""
4088. Difference Between Peaks and Valleys
https://leetcode.com/problems/difference-between-peaks-and-valleys/

Pattern: Scan interior peaks and valleys, then subtract sums
Time: O(n)  Space: O(1)
A peak is strictly greater than both neighbors. A valley is
strictly smaller than both neighbors. Endpoints are neither.
Return peak sum minus valley sum. 3 ≤ n ≤ 100, |nums[i]| ≤ 100.

EN:
Walk every interior index. Add nums[i] to the peak sum when it
is strictly larger than both neighbors, and add it to the valley
sum when it is strictly smaller than both. Equal neighbors are
neither a peak nor a valley. The answer is the peak sum minus
the valley sum, which may be negative.

UZ:
Har bir ichki indeksni ko'rib chiqamiz. nums[i] ikkala qo'shnisidan
qat'iy katta bo'lsa, uni cho'qqi yig'indisiga qo'shamiz; ikkala
qo'shnisidan qat'iy kichik bo'lsa, vodiy yig'indisiga qo'shamiz.
Teng qo'shnilar na cho'qqi, na vodiy. Javob cho'qqi yig'indisidan
vodiy yig'indisini ayirishdir va manfiy bo'lishi mumkin.
"""


class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        peaks = 0
        valleys = 0
        for i in range(1, len(nums) - 1):
            if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
                peaks += nums[i]
            elif nums[i] < nums[i - 1] and nums[i] < nums[i + 1]:
                valleys += nums[i]
        return peaks - valleys
