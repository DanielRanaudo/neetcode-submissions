# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        def dfs(curr, maxSeen):
            nonlocal res
            if not curr:
                return
            if curr.val >= maxSeen:
                res += 1
            maxSeen = max(maxSeen, curr.val)
            dfs(curr.left, maxSeen)
            dfs(curr.right, maxSeen)
        
        dfs(root, -200)
        return res