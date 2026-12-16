class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        #optimla solution
        n=len(nums)
        result=[]
        
        def solver(index,subset,total):
            if total>target or index>=n:
                return

            if total==target:
                result.append(subset.copy())
                return

            subset.append(nums[index])
            new_total=total+nums[index]
            solver(index,subset,new_total)
            subset.pop()
            new_total=total
            solver(index+1,subset,new_total)

        solver(0,[],0)
        return result

            

            
    

        