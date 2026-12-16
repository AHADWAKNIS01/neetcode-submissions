class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #optimal approach
        n=len(nums)
        left=0
        right=n-1
        def recursives(left,right):
            if left>right:
                return -1

            mid=(left+right)//2
            if target==nums[mid]:
                return mid

            elif target<nums[mid]:
                return recursives(left,mid-1)

            else:
                return recursives(mid+1,right)

        return recursives(left, right)