# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        if split occurs cur node is lca
        if we root is p or q cur node is lca
        else lca is on the left or the right
        """
        # elif (root.val > p.val and root.val < q.val) or (root.val > q.val and root.val < p.val):
        if not root:
            return None
        
        if root.val == p.val:
            return p
        elif root.val == q.val:
            return q

        elif p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        elif p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        else:
            return root




        return helper()

