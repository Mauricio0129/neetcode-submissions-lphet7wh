import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {
            "+": operator.add, 
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv
        }
        stack = []

        for element in tokens:
            if element in ops:
                if len(stack) >= 2:
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(int(ops[element](a, b)))
            else:
                stack.append(int(element))
        return int(stack.pop())