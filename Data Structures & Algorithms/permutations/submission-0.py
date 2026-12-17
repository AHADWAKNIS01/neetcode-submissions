class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        #optimal approach
        n=len(nums)
        result=[]
        
        def solver(index,subset):
            if index==n:
                result.append(subset.copy())
                return
            
            if index>n:
                return 

            for num in nums:
                if num in subset:
                    continue

                subset.append(num)
                solver(index+1,subset)
                subset.pop()
                

        solver(0,[])
        return result

