class Solution:
    def simplifyPath(self, path: str) -> str:
        pathlist = path.split("/")

        stack = []

        for p in pathlist:
            if stack and p == "..":
                stack.pop()
            elif p != '.' and p != ".." and p != "":
                 stack.append(p)

        result = "/"

        for i, p in enumerate(stack):
            result += p 
            if i != len(stack) - 1:
                result += "/"

        return result
