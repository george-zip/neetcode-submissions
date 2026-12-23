class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def helper(i, combo, total):
            if total == target:
                result.append(combo[:])
                return
            if total > target or i >= len(nums):
                return
            num = nums[i]
            helper(i, combo + [num], total + num)
            helper(i + 1, combo, total)
        helper(0, [], 0)
        return result
            