# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(r, s):
            if not r and not s:
                return True
            if s and r and s.val == r.val:
                return sameTree(r.right, s.right) and sameTree(r.left, s.left)
            
            return False
        if not subRoot: return True
        if not root: return False

        if sameTree(root, subRoot):
            return True
        return (self.isSubtree(root.right, subRoot) or self.isSubtree(root.left, subRoot))
       
        