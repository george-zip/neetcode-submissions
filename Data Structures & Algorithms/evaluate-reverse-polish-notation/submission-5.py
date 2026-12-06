import math

def is_num(c):
    try:
        float(c)
        return True
    except:
        return False

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if is_num(token):
                stack.append(int(token))
            else:
                print(token)
                b = stack.pop()
                a = stack.pop()
                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))
            # print(stack)
        return stack[0]

