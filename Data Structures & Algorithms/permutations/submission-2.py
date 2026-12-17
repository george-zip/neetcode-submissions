class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        results = []
        n = len(nums)
        def helper(i, values):
            if i >= n:
                results.append(values.copy())
                return
            for j in range(i, n):
                values[i], values[j] = values[j], values[i]
                helper(i + 1, values)
                values[i], values[j] = values[j], values[i]
        helper(0, nums)
        return results
