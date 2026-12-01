class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        curr = []
        res = []
        unvisited = set(nums) 
        def dfs():
            if len(curr) == len(nums):
                return res.append(curr.copy())
           
            for v in unvisited.copy():
                curr.append(v)
                unvisited.remove(v)
                dfs()
                curr.pop()
                unvisited.add(v)

        dfs() 
        return res