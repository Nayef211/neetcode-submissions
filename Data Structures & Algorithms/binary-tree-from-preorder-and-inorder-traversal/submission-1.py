# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        invertedInorderIdx = {v:i for i, v in enumerate(inorder)}
        l, r = 0, len(inorder)-1
        preorderIdx = 0
        
        def helper(cur, l, r):
            nonlocal preorderIdx 
            curVal = preorder[preorderIdx]
            cur.val = curVal
            curIdx = invertedInorderIdx[curVal]

            if curIdx - 1 >= l:
                cur.left = TreeNode()
                preorderIdx += 1
                helper(cur.left, l, curIdx-1)
            
            if curIdx + 1 <= r:
                cur.right = TreeNode()
                preorderIdx += 1
                helper(cur.right, curIdx + 1, r)


        root = TreeNode()
        helper(root, l, r)

        return root

