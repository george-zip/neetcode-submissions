pairs = {
    ")": "(",
    "}": "{",
    "]": "["
}

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in "({[":
                stack.append(c)
            else:
                if not stack:
                    return False
                left = stack.pop()
                if left != pairs[c]:
                    return False
        return not stack