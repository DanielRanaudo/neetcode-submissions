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
        queue = deque()
        queue.append(root)

        res = []
        frontier = []
        while queue:
            nextQueue = deque()         
            while queue:
                curr = queue.popleft()
                frontier.append(curr.val)
                if curr.left:
                    nextQueue.append(curr.left)
                if curr.right:
                    nextQueue.append(curr.right)
            
            #now that the queue is empty
            res.append(frontier)

            queue = nextQueue
            frontier = []

        return res

            





                

            