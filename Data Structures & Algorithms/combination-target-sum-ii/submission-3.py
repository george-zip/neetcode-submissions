class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        output = []
        candidates.sort()
        def helper(i, combo_so_far, total_so_far):
            if total_so_far == target:
                output.append(combo_so_far.copy())
                return
            if total_so_far > target or i >= len(candidates):
                return
            num = candidates[i]
            combo_so_far.append(num)
            total_so_far += num
            helper(i + 1, combo_so_far, total_so_far)
            combo_so_far.pop()
            total_so_far -= num
            while i + 1 < len(candidates) and num == candidates[i + 1]:
                i += 1
            helper(i + 1, combo_so_far, total_so_far)
        helper(0, [], 0)
        return output
            