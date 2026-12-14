class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = [[]]
        def backtrack(i):
            if i < len(nums):
                n = len(output)
                for j in range(n):
                    l = output[j].copy()
                    l.append(nums[i])
                    output.append(l)
                backtrack(i + 1)
        backtrack(0)
        return output