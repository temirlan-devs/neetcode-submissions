class Solution:
    def simplifyPath(self, path: str) -> str:
        
        # O(n) - time, where n is the length of path
        # because split() goes through every character of path to find the '/'
        # O(n) - space
        # Because
        # 1. It builds a list that has at most n + 1 slots as there can be at most n + 1 pieces (piece strings).
        # It happens when ever char in path is a delimiter itself
        # 2. It builds piece strings whose length overall is definitenly <= n, because split delimiter is dropeed
        pathlist = path.split('/')

        # O(n) - space
        # Stack might store all the reference to pieces (piece strings) from pathlist which has at most n + 1 references
        stack = []

        # O(n) - time
        for p in pathlist:

            if p == '..':
                if stack: stack.pop()
            elif p != '.' and p != '':
                stack.append(p)
            

        # .join(stack) -> O(L) - time. L is the length of string it builds
        # L is <= n because n is the length of path which has all the string pieces in it + "/"s -> O(n) - time
        # O(L) - space, because it builds a new string. L <= n (explanation above) -> O(n) - space
        # In conclusion: .join(stack) -> O(n) - time/space

        # "/" + result of join is O(n + 1) time because we rebuild a string with the result of join (O(n)) with "/" (O(1))
        # Meaning that we go through ever character in the result of join (O(n)) and "/" (O(1))
        # O(n + 1) - space because we have a new string by combinging result of join (O(n)) with "/" (O(1))
        # In conclusion: "/" + "/".join(stack) -> O(n + 1) -> O(n) - time/space
        
        # Overall O(n) + O(n) -> O(n) - time/space
        return "/" + "/".join(stack)

# Time Complexity: O(n)
# Space Complexity: O(n)
            