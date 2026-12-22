class Solution:
    def simplifyPath(self, path: str) -> str:
        
        stack = []
        patharr = path.split("/")

        for p in patharr:

            if p == '..':
                if stack: stack.pop()
            elif p != '.' and p != '':
                stack.append(p)


        return "/" + "/".join(stack) 
