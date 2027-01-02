class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        n = len(nums)
        def helper(x):
            if x >= n:
                result.append(nums.copy())
                return
            for j in range(x, n):
                nums[x], nums[j] = nums[j], nums[x]
                helper(x + 1)
                nums[x], nums[j] = nums[j], nums[x]
        helper(0)
        return result