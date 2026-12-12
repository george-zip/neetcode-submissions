class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combinations = []
        def find_combinations(combo_so_far, total, i):
            if total == target:
                combinations.append(combo_so_far.copy())
            elif i >= len(nums):
                return
            elif total < target:
                num = nums[i]
                find_combinations(combo_so_far + [num], total + num, i)
                find_combinations(combo_so_far, total, i + 1)
        find_combinations([], 0, 0)
        return combinations