class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = []
        def helper(i, current_set):
            if i >= len(nums):
                output.append(current_set.copy())
                return
            # backtrack with nums[i]
            current_set.append(nums[i])
            helper(i + 1, current_set)
            # backtrack without nums[i]
            current_set.pop()
            helper(i + 1, current_set)
        helper(0, [])
        return output