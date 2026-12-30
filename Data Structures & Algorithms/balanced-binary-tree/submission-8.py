# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        # O(n) - time, as it visits every node once
        # O(h) - space: the call stack grows up to h frames deep, where h is the height of the tree
        # Best case (balanced tree): h = log n -> O(log n)
        # Worst case (a straight line): h = n -> O(n)
        def dfs(root):
            if not root:
                return [True, 0]

            left = dfs(root.left)
            right = dfs(root.right)
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1

            return [balanced, 1 + max(left[1], right[1])]

        return dfs(root)[0]


# Time Complexity: O(n)
# Space Complexity: O(h)
# Best case: O(log n). Worst case: O(n)