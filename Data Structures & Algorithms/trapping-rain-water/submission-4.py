class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left_to_right = [0] * n
        for i in range(1, n):
            left_to_right[i] = max(left_to_right[i - 1], height[i - 1])
        right_to_left = [0] * n
        for i in range(n - 2, -1, -1):
            right_to_left[i] = max(right_to_left[i + 1], height[i + 1])
        total_water = 0
        for i in range(1, n - 1):
            total_water += max(0, min(left_to_right[i], right_to_left[i]) - height[i])
        return total_water      