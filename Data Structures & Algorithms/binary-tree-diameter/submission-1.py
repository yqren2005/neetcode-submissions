# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0

        # post order traversal
        def dfs(node):
            nonlocal ans
            if not node:
                return 0

            # left child's depth (+1) to node
            leftBranch = dfs(node.left)

            # right child's depth to node
            rightBranch = dfs(node.right)

            # diameter across this node
            diameter = leftBranch + rightBranch
            ans = max(ans, diameter)
            
            # return this node's depth to its parent
            return max(leftBranch, rightBranch) + 1
        
        dfs(root)
        return ans
        # O(n) | O(h)

