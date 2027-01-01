class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        n = len(nums)
        def helper(i, subset):
            if i >= n:
                result.append(subset.copy())
                return
            subset.append(nums[i])
            helper(i + 1, subset)
            subset.pop()
            while i + 1 < n and nums[i] == nums[i + 1]:
                i += 1
            helper(i + 1, subset)
        helper(0, [])
        return result