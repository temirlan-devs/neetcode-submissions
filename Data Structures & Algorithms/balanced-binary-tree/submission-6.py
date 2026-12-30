# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(root):
            if not root: 
                return [True, 0]

            left = dfs(root.left)
            right = dfs(root.right)
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1

            return [balanced, 1 + max(left[1], right[1])]

        return dfs(root)[0]

'''

Test

Case 1:
	
1

return dfs(1)[0]: -> True
	left = dfs(none) = [True, 0]
	right = dfs(none) = [True, 0]
	balanced = True and True and True
	return [True, 1]


Case 2:
  1
2

return dfs(1)[0]: -> True
	left = dfs(2): -> [True, 1]
		left = dfs(none) = [True, 0]
		right = dfs(none) = [True, 0]
		balanced = True and True and True
		return [True, 1]
	right = dfs(none) = [True, 0]
	balanced = True and True and True
	return [True, 2]

Case 3:
  1
2  3
    4
     5

return dfs(1)[0]: -> False
	left = dfs(2): -> [True, 1]
		left = dfs(None) = [True, 0]
		right = dfs(None) = [True, 0]
		balanced = True and True and True
		return [True, 1]
	right = dfs(3): -> [False, 3]
		 left = dfs(none) = [True, 0]
		 right = dfs(4): -> [True, 2]
			   left = dfs(None) = [True, 0]
			   right = dfs(5): -> [True, 1]
				     left = dfs(None) = [True, 0]	
				     right = dfs(None) = [True, 0]
				     balanced = True and True and True
				     return [True, 1]
		           balanced = True and True and True
			   return [True, 2]
		 balanced = True and True and False
		 return [False, 3]
	balanced = True and False and False
	return [False, 4]



'''