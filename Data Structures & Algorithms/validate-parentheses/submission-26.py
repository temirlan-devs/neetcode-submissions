class Solution:
    def isValid(self, s: str) -> bool:
        
        match = {'{': '}', '(': ')', '[': ']'}
        stack = []

        for b in s:
            if b in match:
                stack.append(b)
            else:
                if not stack or match[stack[-1]] != b:
                    return False
                else:
                    stack.pop()

        return not stack
