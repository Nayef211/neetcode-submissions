# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        self.maxDepthRes = 0
        
        def helper(root, curDepth):
            if not root:
                self.maxDepthRes = max(curDepth, self.maxDepthRes)
                return

            helper(root.left, curDepth + 1)
            helper(root.right, curDepth + 1)

        helper(root, 0)

        return self.maxDepthRes
        