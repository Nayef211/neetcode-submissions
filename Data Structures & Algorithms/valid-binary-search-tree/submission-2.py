# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def helper(cur, left, right) -> bool:
            if not cur:
                return True
            if not left < cur.val < right:
                return False

            return True and helper(cur.left, left, cur.val) and helper(cur.right, cur.val, right)



        return helper(root, float("-inf"), float("inf"))