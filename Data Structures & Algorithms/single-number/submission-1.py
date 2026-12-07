class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        #optimal approach:using xor 
        #a ^ a = 0
        #a ^ 0 = a
        #0 ^ a = a
        ans=0
        for num in nums:
            ans=ans^num

        return ans
            

        

        