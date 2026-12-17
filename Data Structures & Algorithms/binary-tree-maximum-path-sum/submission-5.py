# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        """
        dfs from the root

        3 cases:
        - what is the max we can get splitting from a given node
        - so compute the max on the left subtree and the right subtree
        - and then for a given node check the max if we are allowed to split vs if we aren't allowed to split
        - when returning to a parent we take the max of the left or the right subtree and 0 and add it to the current nodes value
        """

        maxSum = float("-inf")
        def dfsHelper(cur):
            if not cur:
                return 0
            
            # leftMax = rightMax = 0
            # if cur.left:
            # if cur.right:

            leftMax = dfsHelper(cur.left)
            rightMax = dfsHelper(cur.right)
            leftMax = max(0, leftMax)
            rightMax = max(0, rightMax)

            nonlocal maxSum
            maxSum = max(maxSum, leftMax + cur.val + rightMax)

            return cur.val + max(leftMax, rightMax)


        dfsHelper(root)
        return maxSum