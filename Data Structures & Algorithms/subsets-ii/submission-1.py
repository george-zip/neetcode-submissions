class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        def helper(i, combo_so_far):
            if i >= len(nums):
                result.append(combo_so_far.copy())
                return
            combo_so_far.append(nums[i])
            helper(i + 1, combo_so_far)
            combo_so_far.pop()
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            helper(i + 1, combo_so_far)
        helper(0, [])
        return result