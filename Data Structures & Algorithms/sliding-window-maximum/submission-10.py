from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        queue = deque() # indexes
        left = 0
        for right, num in enumerate(nums):
            while queue and num > nums[queue[-1]]:
                queue.pop()
            queue.append(right)

            if left > queue[0]:
                queue.popleft()

            if right - left + 1 >= k:
                result.append(nums[queue[0]])
                left += 1
        return result
        