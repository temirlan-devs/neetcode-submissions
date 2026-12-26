class Solution:
    def simplifyPath(self, path: str) -> str:
        
        pathlist = path.split('/')
        stack = []

        for p in pathlist:

            if p == '..':
                if stack: stack.pop()
            elif p != '.' and p != '':
                stack.append(p)
            

        return "/" + "/".join(stack)
            