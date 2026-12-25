class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        n = len(nums)
        def helper(i, subset):
            if i >= n:
                result.append(subset.copy())
                return
            num = nums[i]
            subset.append(num)
            helper(i + 1, subset)
            subset.pop()
            helper(i + 1, subset)
        helper(0, [])
        return result