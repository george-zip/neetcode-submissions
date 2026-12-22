class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        n = len(nums)
        nums.sort()
        def helper(i, subset_so_far):
            if i >= n:
                result.append(subset_so_far.copy())
                return
            num = nums[i]
            subset_so_far.append(num)
            helper(i + 1, subset_so_far)
            subset_so_far.pop()
            while i + 1 < n and num == nums[i + 1]:
                i += 1
            helper(i + 1, subset_so_far)
        helper(0, [])
        return result            