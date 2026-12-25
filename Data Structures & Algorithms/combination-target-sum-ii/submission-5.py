class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        n = len(candidates)
        candidates.sort()
        def helper(i, combo, total):
            if total == target:
                result.append(combo.copy())
                return
            if total > target or i >= n:
                return
            num = candidates[i]
            combo.append(num)
            helper(i + 1, combo, total + num)
            combo.pop()
            while i + 1 < n and candidates[i + 1] == num:
                i += 1
            helper(i + 1, combo, total)
        helper(0, [], 0)
        return result