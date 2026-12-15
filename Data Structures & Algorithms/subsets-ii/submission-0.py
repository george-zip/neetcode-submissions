class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()
        n = len(nums)
        def helper(i, current_subset):
            if i >= n:
                output.append(current_subset.copy())
                return
            current_subset.append(nums[i])
            # include one
            helper(i + 1, current_subset)
            current_subset.pop()
            while i + 1 < n and nums[i] == nums[i + 1]:
                i += 1
            helper(i + 1, current_subset)
        helper(0, [])
        return output