from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
            
        cur_level = [root]
        next_level = []

        level_order = []
        while cur_level:
            level_order.append([])

            for node in cur_level:
                level_order[-1].append(node.val)

                if node.left:
                    next_level.append(node.left)

                if node.right:
                    next_level.append(node.right)


            cur_level = next_level
            next_level = []

        return level_order

