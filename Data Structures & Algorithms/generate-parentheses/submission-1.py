class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def helper(open_count, close_count, parens):
            if open_count == close_count == n:
                result.append(parens)
                return
            if open_count < n:
                helper(open_count + 1, close_count, parens + "(")
            if close_count < open_count:
                helper(open_count, close_count + 1, parens + ")")

        helper(0, 0, "")
        return list(result)