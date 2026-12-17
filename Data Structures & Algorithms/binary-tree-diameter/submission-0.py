# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0

        def dfs(node): # return node's longest branch
            nonlocal ans
            if not node:
                return 0
            leftBranch = dfs(node.left)
            rightBranch = dfs(node.right)
            diameter = leftBranch + rightBranch
            ans = max(ans, diameter)
            return max(leftBranch, rightBranch) + 1
        
        dfs(root)
        return ans

