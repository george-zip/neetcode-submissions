class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def helper(left, right, parens):
            if left == right == n:
                result.append(parens)
                return
            if left < n:
                helper(left + 1, right, parens + "(")
            if right < left:
                helper(left, right + 1, parens + ")")
        helper(0, 0, "")
        return result
