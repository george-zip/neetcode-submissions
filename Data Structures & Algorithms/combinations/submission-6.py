class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        def helper(i, combo):
            if len(combo) == k:
                result.append(combo.copy())
                return
            if i > n:
                return
            combo.append(i)
            helper(i + 1, combo)
            combo.pop()
            helper(i + 1, combo)
        helper(1, [])
        return result