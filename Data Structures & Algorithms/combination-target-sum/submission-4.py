class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        n = len(nums)
        def helper(i, combo, total):
            if total == target:
                result.append(combo.copy())
                return
            if total > target or i >= len(nums):
                return
            num = nums[i]
            combo.append(num)
            helper(i, combo, total + num)
            combo.pop()
            helper(i + 1, combo, total)
        helper(0, [], 0)
        return result