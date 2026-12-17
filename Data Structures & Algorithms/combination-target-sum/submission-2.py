class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def helper(i, combo_so_far, total_so_far):
            if total_so_far == target:
                result.append(combo_so_far.copy())
                return
            if i >= len(nums) or total_so_far > target:
                return 
            num = nums[i]
            total_so_far += num
            combo_so_far.append(num)
            helper(i, combo_so_far, total_so_far)
            total_so_far -= num
            combo_so_far.pop()
            helper(i + 1, combo_so_far, total_so_far)
        helper(0, [], 0)
        return result