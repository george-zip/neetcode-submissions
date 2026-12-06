class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        right_to_left = [0] * n
        for i in range(n - 2, -1, -1):
            right_to_left[i] = max(right_to_left[i + 1], height[i + 1])
        # print(right_to_left)
        total_water = 0
        prefix_height = height[0]
        for i in range(1, n - 1):
            total_water += max(
                min(prefix_height, right_to_left[i]) - height[i],
                0
            )
            prefix_height = max(prefix_height, height[i])
        return total_water
