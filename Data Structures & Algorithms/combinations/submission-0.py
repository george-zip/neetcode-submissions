class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        output = []
        def helper(i, combo_so_far):
            if len(combo_so_far) >= k:
                output.append(combo_so_far[:])
                return
            if i > n:
                return
            combo_so_far.append(i)
            helper(i + 1, combo_so_far)
            combo_so_far.pop()
            helper(i + 1, combo_so_far)
        helper(1, [])
        return output

            