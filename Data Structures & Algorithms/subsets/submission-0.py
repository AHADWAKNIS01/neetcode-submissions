class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        #optimal backtracking approaching
        n=len(nums)
        result=[]
        def solver(index,subset):
            
            if index>=n:
                result.append(subset.copy())
                return
            

            subset.append(nums[index])
            solver(index+1,subset)
            subset.pop()
            solver(index+1,subset)

        solver(0,[])
        return result