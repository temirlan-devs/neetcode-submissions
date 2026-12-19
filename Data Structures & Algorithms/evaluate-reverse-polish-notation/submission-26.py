class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []
        total = 0

        for t in tokens:
            if t == '+':
                stack.append(stack.pop() + stack.pop())
            
            elif t == '-':
                top = stack.pop()
                newTop = stack.pop() - top
                stack.append(newTop)

            elif t == "*":
                stack.append(stack.pop() * stack.pop())

            elif t == '/':
                top = stack.pop()
                newTop = int(stack.pop() / top)
                stack.append(newTop)
            
            else:
                stack.append(int(t))

        return stack.pop()
