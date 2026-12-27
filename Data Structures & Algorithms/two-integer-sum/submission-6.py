class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = None
        previous = {}
        for idx, num in enumerate(nums):
            if target - num in previous:
                result = [previous[target - num], idx]
                break
            previous[num] = idx
        return result
