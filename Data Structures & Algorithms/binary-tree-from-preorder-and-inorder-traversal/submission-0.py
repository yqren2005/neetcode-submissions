# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # both lists have unique values only
        val_idx = {}
        for i, num in enumerate(inorder):
            val_idx[num] = i
        pre_idx = 0

        def build(left, right):
            if left > right:
                return None
            
            nonlocal pre_idx
            root_val = preorder[pre_idx]
            pre_idx += 1
            root = TreeNode(root_val)
            mid = val_idx[root_val]
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            return root

        return build(0, len(preorder) - 1)

        # O(n)|O(n)


