class Solution:
    def findMin(self, nums: List[int]) -> int:
        #brute force solution:compare every solution

        n=len(nums)
        min_element=float("inf")
        for i in range(n):
            min_element=min(nums[i],min_element)

        return min_element
        

            
                