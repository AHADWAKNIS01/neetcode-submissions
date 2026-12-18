class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        #optimal solution:this is using for loop and it does need extra the recursive called
        n=len(nums)
        nums.sort()
        result=[]

        def solver(index,subset):
            result.append(subset.copy())
           

            for i in range(index,n):
                if i>index and nums[i]==nums[i-1]:
                    continue

                subset.append(nums[i])
                solver(i+1,subset)
                subset.pop()

            

                

        solver(0,[])
        return result



        