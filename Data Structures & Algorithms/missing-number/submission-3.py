class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        #optimal solution:using sum of number formula
        n=len(nums)
        expected=n*(n+1)//2
        actual=sum(nums)
        
        missing=expected-actual
        return missing
