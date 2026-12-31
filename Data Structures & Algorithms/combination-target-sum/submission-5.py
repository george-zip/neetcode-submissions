class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        nums.sort()
        n = len(nums)
        def helper(i, combo, total):
            if total == target:
                result.append(combo.copy())
                return
            if i >= n or total > target:
                return
            combo.append(nums[i])
            total += nums[i]
            helper(i, combo, total)
            combo.pop()
            total -= nums[i]
            while i < n - 1 and nums[i] == nums[i + 1]:
                i += 1
            helper(i + 1, combo, total)
        helper(0, [], 0)
        return result