# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        #the height of each subtree should be of difference no more than one
        def getHeight(curr):
            if not curr:
                return 0
            return 1 + max(getHeight(curr.left), getHeight(curr.right))
        
        if not root:
            return True
        
        left = getHeight(root.left)
        right = getHeight(root.right)

        if abs(left - right) > 1:
            return False

        return self.isBalanced(root.right) and self.isBalanced(root.left)