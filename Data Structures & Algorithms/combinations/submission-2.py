class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        def helper(start, combo):
            if len(combo) == k:
                result.append(combo.copy())
                return
            for i in range(start, n + 1):
                combo.append(i)
                helper(i + 1, combo)
                combo.pop()
        helper(1, [])
        return result