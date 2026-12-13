class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        output = []
        n = len(nums)
        def get_combinations(combo_so_far, total, i):
            if i < n:
                if total == target:
                    output.append(combo_so_far.copy())
                elif total < target:
                    num = nums[i]
                    get_combinations(
                        combo_so_far + [num],
                        total + num,
                        i
                    )
                    get_combinations(
                        combo_so_far, total, i + 1
                    )
        get_combinations([], 0, 0)
        return output