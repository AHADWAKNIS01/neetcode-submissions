class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #search every element and check if exist or not
        n=len(nums)
        for i in range(n):
            if nums[i]==target:
                return i

        return -1