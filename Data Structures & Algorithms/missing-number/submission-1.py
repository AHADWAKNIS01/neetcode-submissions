class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        #usign hash set
        n=len(nums)
        s=set(nums)#remove the duplicate
        for i in range(n+1):
            if i not in s:
                return i
