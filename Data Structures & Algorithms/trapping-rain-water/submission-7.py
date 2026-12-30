class Solution:
    def trap(self, height: List[int]) -> int:
        total_water = 0
        n = len(height)
        postfix_heights = [0] * n
        for i in range(n - 2, -1, -1):
            postfix_heights[i] = max(
                postfix_heights[i + 1],
                height[i + 1]
            )
        prefix_height = height[0] 
        for i in range(1, n - 1):
            water_here = min(prefix_height, postfix_heights[i]) - height[i]
            total_water += max(water_here, 0)
            prefix_height = max(prefix_height, height[i])
        return total_water