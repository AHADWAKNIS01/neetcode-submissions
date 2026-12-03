class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #O(n) time, O(n) space.
        dic={}
        n=len(nums)
        for i in range(n):
            num=nums[i]
            diff=target-nums[i]

            if diff in dic:
                return [dic[diff],i]
            
            dic[num]=i