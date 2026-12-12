class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [[]]
        def get_subsets(i):
            if i < len(nums):
                num = nums[i]
                n = len(result)
                for j in range(n):
                    new_sbt = result[j].copy()
                    new_sbt.append(num)
                    result.append(new_sbt)
                get_subsets(i + 1)
        get_subsets(0)
        return result