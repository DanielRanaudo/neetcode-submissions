# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        q = deque()
        q.append(root)
        first = True
        res = []
        while q:
            nextQ = deque() 
            while q:
                curr = q.popleft()
                if first:
                    res.append(curr.val)
                    first = False
                if curr.right:
                    nextQ.append(curr.right)
                if curr.left:
                    nextQ.append(curr.left)
            q = nextQ
            first = True

        return res

        