brackets = {
    "}":"{",
    "]":"[",
    ")":"("
}

class Solution:
    def isValid(self, s: str) -> bool:
        op_stack = []
        for c in s:
            if c in brackets:
                if not op_stack:
                    return False
                op = op_stack.pop()
                if op != brackets[c]:
                    return False
            else:
                op_stack.append(c)
        return not op_stack