class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        #for n=2 We need to generate 2 opening and 2 closing brackets.  2 * n   
        #optimal approach 
        result=[]
        def solver(open,close,subset):
            if len(subset)==2*n:
                result.append(subset)
                return 
            
            if open<n:
                solver(open+1,close,subset + "(")

            if close<open:
                solver(open,close+1,subset+")")

            
            
        solver(0,0,"")
        return result