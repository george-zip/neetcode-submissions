class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        output = []
        candidates.sort()
        n = len(candidates)
        def find_combinations(combo_so_far, total, i):
            # print(f"{combo_so_far=},{i=},{total=}")
            if total == target:
                output.append(combo_so_far.copy())
                return
            if i >= n:
                return
            if total < target:
                num = candidates[i]
                find_combinations(
                    combo_so_far + [num],
                    total + num,
                    i + 1 
                )
                while i + 1 < n and candidates[i] == candidates[i + 1]:
                    i += 1
                find_combinations(
                    combo_so_far,
                    total,
                    i + 1
                )
        find_combinations([], 0, 0)
        return output