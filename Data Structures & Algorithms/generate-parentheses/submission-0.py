class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        curr = []

        #i denotes the number of parenthesis left 
        def backtrack(openN, closedN):
            if openN == closedN == n:
                res.append("".join(curr))
            
            if openN < n:
                curr.append("(")
                backtrack(openN + 1, closedN)
                curr.pop()
            if closedN < openN:
                curr.append(")")
                backtrack(openN, closedN + 1)
                curr.pop()

        
        backtrack(0, 0)
        return res

            


        