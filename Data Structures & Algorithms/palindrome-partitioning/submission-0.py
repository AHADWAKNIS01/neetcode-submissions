class Solution:
    def partition(self, s: str) -> List[List[str]]:
        #optimal approach
        n=len(s)
        result=[]


        def solver(index,subset):
            if index==n:
                result.append(subset.copy())
                return

            for i in range(index,n):
                sub=s[index:i+1]

                if sub==sub[::-1]:
                    subset.append(sub)
                
                    solver(i+1,subset)
                    subset.pop()

            

        solver(0,[])
        return result
                    



            

        