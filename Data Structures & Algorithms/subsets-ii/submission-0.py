class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        #optimal solution:there is another optimal available
        n=len(nums)
        nums.sort()
        result=[]

        def solver(index,subset):
            if index >= n:
                result.append(subset.copy())
                return

            subset.append(nums[index])
            solver(index+1,subset)
            subset.pop()

            while index+1<n and nums[index+1]==nums[index] :
                index+=1

            solver(index+1,subset)

        solver(0,[])
        return result



        