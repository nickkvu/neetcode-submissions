class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = {'+', '-', '*', '/'}

        for item in tokens :
            if item in operands :
                a = stack.pop()
                b = stack.pop()

                if item == '+' :
                    stack.append(b + a)
                elif item == '-' :
                    stack.append(b - a)
                elif item == "*" :
                    stack.append(b * a)
                else :
                    stack.append(int(b / a))
            
            else :
                stack.append(int(item))
        
        return stack[0]