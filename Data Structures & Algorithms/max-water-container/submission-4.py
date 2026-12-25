class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = 0
        lo, hi = 0, len(heights) - 1
        while lo < hi:
            max_water = max(
                max_water,
                (hi - lo) * min(heights[lo], heights[hi])
            )
            if heights[lo] < heights[hi]:
                lo += 1
            else:
                hi -= 1
        return max_water