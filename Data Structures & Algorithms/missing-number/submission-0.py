class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        #brute force approach
        n=len(nums)
        for i in range(n+1):
            if i not in  nums:
                return i